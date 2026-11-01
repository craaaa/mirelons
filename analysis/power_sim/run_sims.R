source("sim_lib.R")
args <- commandArgs(TRUE); design <- args[1]
D_FIRST <- 0.5; D_LAST <- 0.5; D_INT <- 0.5
run_cell <- function(tag, nsim, ...) {
  out <- sprintf(file.path(OUT, "res/%s.csv"), tag); if (file.exists(out)) return(invisible())
  t0 <- Sys.time()
  r <- mclapply(seq_len(nsim), function(s) {
    set.seed(1e5 * nchar(tag) + s + sum(utf8ToInt(tag)))
    x <- tryCatch(simulate_one(...), error = function(e) NULL)
    if (!is.null(x)) x[, sim := s]; x }, mc.cores = 2)
  r <- rbindlist(r); r[, tag := tag]; fwrite(r, out)
  cat(tag, nrow(r) / 4, "sims", format(Sys.time() - t0), "\n")
}
dir.create(file.path(OUT, "res"), recursive = TRUE, showWarnings = FALSE)
topics <- unique(items0$topic)
if (design == "A") {
  for (N in c(200, 400, 800, 1600)) run_cell(sprintf("A_N%d", N), 200, N = N, items = items0, topics = topics,
                                            d_first = D_FIRST, d_last = D_LAST, d_int = D_INT)
  run_cell("A_N3200", 100, N = 3200, items = items0, topics = topics, d_first = D_FIRST, d_last = D_LAST, d_int = D_INT)
}
if (design == "B") {
  it <- copy(items0)[, unit := src_sent]
  extra <- data.table(option_id = "QF_V2_04_o1", question_id = "QF_V2_04", topic = "fruits", pos = NA_character_,
                      src_sent = 4, n_facts = 5, unit = 4)
  it <- rbind(it, extra)
  for (N in c(200, 400, 800, 1600)) run_cell(sprintf("B_N%d", N), 200, N = N, items = it, topics = topics,
                                            d_first = D_FIRST, d_last = D_LAST, d_int = D_INT, cb = TRUE)
}
if (design == "C") {
  for (k in c(8, 16)) {
    reps <- k / 4
    it <- rbindlist(lapply(seq_len(reps), function(r) copy(items0)[, `:=`(topic = paste0(topic, "_", r),
                       option_id = paste0(option_id, "_", r), question_id = paste0(question_id, "_", r))]))
    for (N in c(400, 800)) run_cell(sprintf("C_k%d_N%d", k, N), 150, N = N, items = it, topics = unique(it$topic),
                                    d_first = D_FIRST, d_last = D_LAST, d_int = D_INT)
  }
}
