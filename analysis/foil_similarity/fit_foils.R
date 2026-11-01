# Run from analysis/foil_similarity/ (after power_sim/build_data.py and overlap.py).
RES <- normalizePath(file.path("..", "..", "results"))
suppressMessages({library(lme4); library(data.table)})
d <- fread(file.path(RES, "power_sim", "options.csv"))   # comes from power_sim/build_data.py
f <- fread(file.path(RES, "foil_similarity", "foils.csv"))
d[, endorsed := as.integer(endorsed == "True" | endorsed == TRUE)]
x <- merge(d, f[, .(option_id, relation, n_content, ov_control, ov_repeat_short, ov_repeat_long, ov_distractor, ov_competing)], by = "option_id")
cat("rows", nrow(x), "foils", uniqueN(x$option_id), "\n")
x[, ov_cond := fcase(level == "control", ov_control, level == "repeat_short", ov_repeat_short,
                     level == "repeat_long", ov_repeat_long, level == "distractor", ov_distractor)]
sdv <- sd(f$ov_control)
x[, ov_z := (ov_control - mean(f$ov_control)) / sdv]
x[, ov_mean := (ov_control + ov_repeat_short + ov_repeat_long + ov_distractor) / 4]
x[, ov_mean_z := (ov_mean - mean(ov_mean)) / sdv][, ov_dev_z := (ov_cond - ov_mean) / sdv]
x[, relation := factor(relation, levels = c("other", "minimal_edit", "partial_true"))]
x[, level := factor(level, levels = c("control", "repeat_short", "repeat_long", "distractor"))]
x[, topic := factor(topic)]; contrasts(x$topic) <- contr.sum(4)
x[, pt := paste(respondent_id, topic)]
x[, interference := as.integer(option_type == "false_interference")][, exact := as.integer(cue_match == "exact")]
x[, opos_c := opt_display_pos - 2.5][, qpos_c := q_display_pos - 3]
ctrl <- glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))
re <- "+ (1 | respondent_id) + (1 | pt) + (1 | option_id)"
fit <- function(fx) glmer(as.formula(paste("endorsed ~", fx, "+ level + topic + opos_c + qpos_c", re)), data = x, family = binomial, control = ctrl)
show <- function(m, terms) { cf <- summary(m)$coefficients; k <- grep(terms, rownames(cf)); print(round(cf[k, , drop = FALSE], 3)); cat("option SD:", round(attr(VarCorr(m)$option_id, "stddev"), 3), "\n") }
cat("\n== m0: overlap only\n"); m0 <- fit("ov_z"); show(m0, "ov_|relation|interf|exact")
cat("\n== m1: + relation\n"); m1 <- fit("ov_z + relation"); show(m1, "ov_|relation|interf|exact")
cat("\n== m2: + relation + foil source + cue exactness + n words\n"); m2 <- fit("ov_z + relation + interference + exact + scale(n_content)"); show(m2, "ov_|relation|interf|exact|n_content")
cat("\n== m3: relation only (no overlap)\n"); m3 <- fit("relation"); show(m3, "relation")
print(anova(m3, m1))
cat("\n== m4: within-foil overlap change across versions (Mundlak)\n"); m4 <- fit("ov_mean_z + ov_dev_z + relation"); show(m4, "ov_|relation")
saveRDS(list(m0 = m0, m1 = m1, m2 = m2, m3 = m3, m4 = m4), "foil_models.rds")
# foil-level descriptives
fr <- x[, .(fa = mean(endorsed)), by = .(option_id, relation, ov_control)]
cat("\nSpearman overlap vs FA, all foils:", round(cor(fr$ov_control, fr$fa, method = "spearman"), 3), "\n")
print(fr[, .(n = .N, mean_fa = round(mean(fa), 3), rho = round(cor(ov_control, fa, method = "spearman"), 2)), by = relation])
fwrite(fr, file.path(RES, "foil_similarity", "foil_rates.csv"))
