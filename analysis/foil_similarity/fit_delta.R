# Run from analysis/foil_similarity/ (after power_sim/build_data.py and overlap.py).
RES <- normalizePath(file.path("..", "..", "results"))
suppressMessages({library(lme4); library(data.table)})
d <- fread(file.path(RES, "power_sim", "options.csv")); f <- fread(file.path(RES, "foil_similarity", "foils.csv"))   # options.csv comes from power_sim/build_data.py
d[, endorsed := as.integer(endorsed == "True" | endorsed == TRUE)]
x <- merge(d, f[, .(option_id, relation, ov_control, ov_repeat_short, ov_repeat_long, ov_distractor)], by = "option_id")
sdv <- sd(f$ov_control)
x[, ov_cond := fcase(level == "control", ov_control, level == "repeat_short", ov_repeat_short, level == "repeat_long", ov_repeat_long, level == "distractor", ov_distractor)]
x[, delta := (ov_cond - ov_control) / 0.1]                 # per +10 points of overlap gained in this version
x[, d_rep := delta * (level %in% c("repeat_short", "repeat_long"))][, d_dist := delta * (level == "distractor")]
x[, ov_z := (ov_control - mean(f$ov_control)) / sdv]
x[, relation := factor(relation, levels = c("other", "minimal_edit", "partial_true"))]
x[, level := factor(level, levels = c("control", "repeat_short", "repeat_long", "distractor"))]
x[, topic := factor(topic)]; contrasts(x$topic) <- contr.sum(4); x[, pt := paste(respondent_id, topic)]
x[, opos_c := opt_display_pos - 2.5][, qpos_c := q_display_pos - 3]
ctrl <- glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))
fm <- endorsed ~ ov_z + relation + d_rep + d_dist + level + topic + opos_c + qpos_c + (1 | respondent_id) + (1 | pt) + (1 | option_id)
m <- glmer(fm, data = x, family = binomial, control = ctrl)
cf <- summary(m)$coefficients; print(round(cf[grep("ov_|relation|d_", rownames(cf)), ], 3))
# with by-option condition slopes (does the within-foil effect survive foil-specific condition effects?)
x[, dist := as.integer(level == "distractor")][, rep := as.integer(level %in% c("repeat_short", "repeat_long"))]
m2 <- glmer(update(fm, . ~ . + (0 + dist | option_id) + (0 + rep | option_id)), data = x, family = binomial, control = ctrl)
cf <- summary(m2)$coefficients; cat("\nwith by-foil condition slopes\n"); print(round(cf[grep("d_", rownames(cf)), ], 3)); print(VarCorr(m2), comp = "Std.Dev.")
# leave-one-foil-out on d_dist
loo <- rbindlist(lapply(unique(x[d_dist != 0]$option_id), function(o) {
  mm <- glmer(fm, data = x[option_id != o], family = binomial, control = ctrl, nAGQ = 0)
  data.table(drop = o, est = fixef(mm)["d_dist"], se = sqrt(diag(vcov(mm)))[names(fixef(mm)) == "d_dist"]) }))
loo[, z := est / se]; print(loo[order(est)][c(1:3, (.N - 1):.N)], digits = 3)
