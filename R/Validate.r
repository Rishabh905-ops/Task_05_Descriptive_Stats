library(dplyr)
library(jsonlite)
library(readr)

data_path <- 'C:\Users\risha\OneDrive\Desktop\Data\Syracuse University Athletics.csv'
out_dir <- 'results'
if (!dir.exists(out_dir)) dir.create(out_dir, recursive = TRUE)

if (!file.exists(data_path)) {
  stop(paste('Data file not found at', normalizePath(data_path)))
}

df <- read_csv(data_path, show_col_types = FALSE)

cols <- tolower(colnames(df))

get_col <- function(cands) {
  for (c in cands) {
    idx <- which(tolower(colnames(df)) == tolower(c))
    if (length(idx) > 0) return(colnames(df)[idx[1]])
  }
  return(NA)
}

player_col <- get_col(c('Player','Athlete','Name'))
game_col <- get_col(c('GameID','Game','Match_ID','Match'))

metrics <- list()
if ('goals' %in% cols) metrics$total_goals <- sum(df$Goals, na.rm = TRUE)
if ('assists' %in% cols) metrics$total_assists <- sum(df$Assists, na.rm = TRUE)
if ('points' %in% cols) metrics$total_points <- sum(df$Points, na.rm = TRUE)

games_played <- NA
if (!is.na(game_col)) {
  games_played <- df %>% distinct(.data[[game_col]]) %>% nrow()
} else {
  date_col <- colnames(df)[grepl('date', tolower(colnames(df)))]
  if (length(date_col) > 0) {
    games_played <- df %>% mutate(.date = as.Date(.data[[date_col[1]]])) %>% distinct(.date) %>% nrow()
  }
}

summary <- list(
  shape = list(rows = nrow(df), columns = ncol(df)),
  games_played = games_played,
  metrics = metrics
)

top_tbl <- NULL
if (!is.na(player_col)) {
  if ('points' %in% cols) {
    top_tbl <- df %>% group_by(.data[[player_col]]) %>%
      summarise(TotalPoints = sum(Points, na.rm = TRUE), .groups = 'drop') %>%
      arrange(desc(TotalPoints)) %>%
      head(10)
  } else if ('goals' %in% cols) {
    top_tbl <- df %>% group_by(.data[[player_col]]) %>%
      summarise(TotalGoals = sum(Goals, na.rm = TRUE), .groups = 'drop') %>%
      arrange(desc(TotalGoals)) %>%
      head(10)
  }
  if (!is.null(top_tbl)) {
    summary$top_performers <- jsonlite::fromJSON(jsonlite::toJSON(top_tbl, dataframe = 'rows', pretty = TRUE))
  }
}


write(jsonlite::toJSON(summary, pretty = TRUE, auto_unbox = TRUE), file.path(out_dir, 'summary_for_llm.json'))


if (!is.null(top_tbl)) {
  readr::write_csv(top_tbl, file.path(out_dir, 'truth_table.csv'))
}

cat('Wrote', file.path(out_dir, 'summary_for_llm.json'), 'and', file.path(out_dir, 'truth_table.csv'), '\n')