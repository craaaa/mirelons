# Run from analysis/power_sim/. Inputs and outputs live in results/power_sim/.
OUT <- normalizePath(file.path("..", "..", "results", "power_sim"))
suppressMessages({library(lme4); library(data.table)})
d <- fread(file.path(OUT, "options.csv"))
d[, endorsed := as.integer(endorsed == "True" | endorsed == TRUE)]
d[, option_is_true := (option_is_true == "True" | option_is_true == TRUE)]
t <- d[option_is_true == TRUE & !is.na(src_sent)]
t[, pos := fifelse(src_sent == 1, "first", fifelse(src_sent == n_facts, "last", "middle"))]
t[, pos := factor(pos, levels = c("middle", "first", "last"))]
t[, level := factor(level, levels = c("control", "repeat_short", "repeat_long", "distractor"))]
t[, topic := factor(topic)]; contrasts(t$topic) <- contr.sum(4)
t[, pid_topic := paste(respondent_id, topic)]
t[, qpos_c := q_display_pos - 3]; t[, opos_c := opt_display_pos - 2.5]; t[, ppos_c := position - 2.5]
cat("rows", nrow(t), " options", uniqueN(t$option_id), " sentences", uniqueN(t$sentence_id), "\n")
print(t[, .N/201/1, by = pos])
ctrl <- glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))
m1 <- glmer(endorsed ~ pos + level + topic + qpos_c + opos_c + ppos_c +
              (1 | respondent_id) + (1 | pid_topic) + (1 | sentence_id) + (1 | option_id),
            data = t, family = binomial, control = ctrl)
print(summary(m1)$coefficients[, 1:4], digits = 3)
print(VarCorr(m1), comp = "Std.Dev.")
saveRDS(m1, file.path(OUT, "m1.rds"))
# position x condition (does Distract remove the last-fact advantage?)
m2 <- update(m1, . ~ . + pos:level)
print(summary(m2)$coefficients[grep(":", rownames(summary(m2)$coefficients)), 1:4], digits = 3)
print(anova(m1, m2))
# item x level random slope (is fact-specific condition effect variance ~0?)
t[, dist := as.integer(level == "distractor")]; t[, rep := as.integer(level %in% c("repeat_short","repeat_long"))]
m3 <- glmer(endorsed ~ pos + level + topic + qpos_c + opos_c + ppos_c +
              (1 | respondent_id) + (1 | pid_topic) + (1 + dist + rep || sentence_id) + (1 | option_id),
            data = t, family = binomial, control = ctrl)
print(VarCorr(m3), comp = "Std.Dev.")
saveRDS(m3, file.path(OUT, "m3.rds"))
fwrite(t, file.path(OUT, "true_single.csv"))
