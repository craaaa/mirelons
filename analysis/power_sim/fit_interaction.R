# Run from analysis/power_sim/. Inputs and outputs live in results/power_sim/.
OUT <- normalizePath(file.path("..", "..", "results", "power_sim"))
suppressMessages({library(lme4); library(data.table)})
t <- fread(file.path(OUT, "true_single.csv"))
t[, pos := factor(pos, levels = c("middle", "first", "last"))]
t[, cond3 := factor(fifelse(level == "control", "SayOnce", fifelse(level == "distractor", "Interfere", "Restated")), levels = c("SayOnce", "Restated", "Interfere"))]
t[, topic := factor(topic)]; contrasts(t$topic) <- contr.sum(4)
t[, rep := as.numeric(cond3 == "Restated")]; t[, dist := as.numeric(cond3 == "Interfere")]
ctrl <- glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))
m <- glmer(endorsed ~ pos * cond3 + topic + qpos_c + opos_c + ppos_c + (1 | respondent_id) + (1 | pid_topic) + (1 + rep + dist || option_id),
           data = t, family = binomial, control = ctrl)
cf <- summary(m)$coefficients; print(round(cf[grep("pos|cond3", rownames(cf)), ], 3))
print(VarCorr(m), comp = "Std.Dev.")
m0 <- update(m, . ~ . - pos:cond3); print(anova(m0, m))
