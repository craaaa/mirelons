# Design D: NEW passages built for a position finding — fixed untested intro, F order-free fact
# sentences, order counterbalanced per listener (random rotation), k passages (each listener hears 4),
# AND passage-to-passage variation in the position effect (random slopes by passage), so a
# significant result generalises over facts, listeners and passages.
source("sim_lib.R")
P$sd_topicslope <- 0.15   # assumed SD of the primacy/recency effect across passages (no estimate available)
make_items <- function(k, F) {
  rbindlist(lapply(seq_len(k), function(t) {
    n_opt <- sample(c(1, 2), F, replace = TRUE)            # 1-2 true options per fact (current mean ~1.9)
    rbindlist(lapply(seq_len(F), function(u) data.table(topic = sprintf("p%02d", t), unit = u,
      option_id = sprintf("p%02d_f%d_o%d", t, u, seq_len(n_opt[u])), question_id = sprintf("p%02d_q%d", t, u))))
  }))
}
simulate_D <- function(N, k, F, d_first, d_last) {
  it <- make_items(k, F)
  topics <- unique(it$topic)
  te <- data.table(topic = topics, u_t = rnorm(k, 0, P$sd_topic),
                   s_tf = rnorm(k, 0, P$sd_topicslope), s_tl = rnorm(k, 0, P$sd_topicslope))
  it[, u_opt := rnorm(.N, 0, P$sd_opt)]
  des <- assign_design(N, topics, 4)
  des[, u_pid := rnorm(1, 0, P$sd_pid), by = pid]; des[, u_pt := rnorm(.N, 0, P$sd_pidtopic)]
  des[, rot := sample(0:(F - 1), .N, replace = TRUE)]
  d <- merge(merge(des, it, by = "topic", allow.cartesian = TRUE), te, by = "topic")
  d[, slot := ((unit - 1 + rot) %% F) + 1]
  d[, `:=`(first = as.numeric(slot == 1), last = as.numeric(slot == F))]
  d[, s_cell := rnorm(1, 0, P$sd_optslope), by = .(option_id, first, last)]
  d[, eta := P$b0 + P$lev[level] + u_t + (d_first + s_tf) * first + (d_last + s_tl) * last + u_pid + u_pt + u_opt + s_cell]
  d[, y := rbinom(.N, 1, plogis(eta))]
  d[, `:=`(level = factor(level, levels = LEVELS), pt = paste(pid, topic), optpos = paste(option_id, first, last))]
  m <- suppressMessages(suppressWarnings(glmer(
    y ~ first + last + level + (1 | pid) + (1 | pt) + (1 | option_id) + (1 + first + last || topic),
    data = d, family = binomial, nAGQ = 0, control = ctrl)))
  cf <- summary(m)$coefficients
  data.table(term = c("first", "last"), est = cf[c("first", "last"), 1], se = cf[c("first", "last"), 2])
}
dir.create(file.path(OUT, "res"), recursive = TRUE, showWarnings = FALSE)
for (k in c(8, 12)) for (N in c(200, 400, 800)) {
  tag <- sprintf("D_k%d_F6_N%d", k, N); out <- sprintf(file.path(OUT, "res/%s.csv"), tag); if (file.exists(out)) next
  t0 <- Sys.time()
  r <- rbindlist(mclapply(seq_len(100), function(s) { set.seed(7e5 + 1000 * k + N + s)
    x <- tryCatch(simulate_D(N, k, 6, 0.25, 0.25), error = function(e) NULL); if (!is.null(x)) x[, sim := s]; x },
    mc.cores = 2))
  r[, tag := tag]; fwrite(r, out); cat(tag, nrow(r) / 2, format(Sys.time() - t0), "\n")
}
