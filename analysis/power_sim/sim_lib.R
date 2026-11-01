# Run from analysis/power_sim/. Inputs and outputs live in results/power_sim/.
OUT <- normalizePath(file.path("..", "..", "results", "power_sim"))
suppressMessages({library(lme4); library(data.table); library(parallel)})
# ---- parameters from the fitted option-level GLMM on multi_v6 (m1, fit_real.R) ----
P <- list(b0 = 0.674, lev = c(control = 0, repeat_short = 0.502, repeat_long = 0.660, distractor = -0.158),
          sd_pid = 0.630, sd_pidtopic = 0.359, sd_opt = 0.559, sd_topic = 0.32,
          sd_optslope = 0.18,   # item x position cell SD (counterbalanced design), anchored on by-fact restatement slope
          sd_distslope = 0.10, # item-specific Distract slope (estimated ~0; 0.10 = conservative)
          b_qpos = -0.037)
LEVELS <- names(P$lev)
items0 <- fread(file.path(OUT, "true_single.csv"))[, .(option_id, question_id, topic, pos, src_sent, n_facts)] |> unique()
ctrl <- glmerControl(optimizer = "nloptwrap", calc.derivs = FALSE)

assign_design <- function(N, topics, n_per) {
  # each participant hears n_per topics (one per condition, Latin-square balanced over conditions)
  k <- length(topics)
  rbindlist(lapply(seq_len(N), function(i) {
    tp <- if (k == n_per) topics else sample(topics, n_per)
    data.table(pid = i, topic = tp, level = LEVELS[((i + seq_along(tp)) %% 4) + 1])
  }))
}
simulate_one <- function(N, items, topics, d_first, d_last, d_int, cb = FALSE, n_per = 4, fit = TRUE) {
  topic_eff <- setNames(rnorm(length(topics), 0, P$sd_topic), topics)
  it <- copy(items)
  it[, u_opt := rnorm(.N, 0, P$sd_opt)]; it[, s_opt := rnorm(.N, 0, P$sd_distslope)]
  des <- assign_design(N, topics, n_per)
  des[, u_pid := rnorm(1, 0, P$sd_pid), by = pid]; des[, u_pt := rnorm(.N, 0, P$sd_pidtopic)]
  if (cb) des[, rot := sample(0:3, .N, replace = TRUE)]  # which rotation of the 4 fact units
  d <- merge(des, it, by = "topic", allow.cartesian = TRUE)
  # randomized question display position
  qs <- unique(d[, .(pid, topic, question_id)])
  qs[, qpos := sample(5, .N), by = .(pid, topic)][, qpos := pmin(qpos, 5)]
  d <- merge(d, qs, by = c("pid", "topic", "question_id"))
  if (cb) {  # rotate fact units: unit u is heard in slot ((u - 1 + rot) %% 4) + 1
    d[, slot := ((unit - 1 + rot) %% 4) + 1]
    d[, pos := factor(fifelse(slot == 1, "first", fifelse(slot == 4, "last", "middle")), levels = c("middle", "first", "last"))]
    d[, s_cell := rnorm(1, 0, P$sd_optslope), by = .(option_id, pos)]
  } else {
    d[, pos := factor(pos, levels = c("middle", "first", "last"))]
    d[, s_cell := 0]
  }
  d[, dist_c := as.numeric(level == "distractor") - 0.25]
  d[, eta := P$b0 + P$lev[level] + topic_eff[topic] + d_first * (pos == "first") + d_last * (pos == "last") +
          d_int * (pos == "last") * dist_c + P$b_qpos * (qpos - 3) + u_pid + u_pt + u_opt + s_opt * dist_c + s_cell]
  d[, y := rbinom(.N, 1, plogis(eta))]
  if (!fit) return(d)
  d[, `:=`(level = factor(level, levels = LEVELS), topic = factor(topic), pt = paste(pid, topic), qpos_c = qpos - 3,
           optpos = paste(option_id, pos), first = as.numeric(pos == "first"), last = as.numeric(pos == "last"))]
  f <- if (cb) y ~ first + last + level + topic + first:dist_c + last:dist_c + qpos_c + (1 | pid) + (1 | pt) + (1 | option_id) + (1 | optpos)
       else    y ~ first + last + level + topic + first:dist_c + last:dist_c + qpos_c + (1 | pid) + (1 | pt) + (1 | option_id)
  m <- suppressMessages(suppressWarnings(glmer(f, data = d, family = binomial, nAGQ = 0, control = ctrl)))
  cf <- summary(m)$coefficients
  keep <- c("first", "last", "last:dist_c", "qpos_c")
  data.table(term = keep, est = cf[keep, 1], se = cf[keep, 2])
}
