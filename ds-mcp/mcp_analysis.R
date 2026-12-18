# INFOTEH 2027, paper 2 (MCP experiment): pre-specified analyses. DRAFT 0.1, 18 December 2026.
# Tested only on simulated data (simulate_runs()). Real input: runs.csv, one row per run, made from run.json files.
#
# runs.csv columns: run_id, task_id, system (carbon|hds), condition (none|mcp[|designmd]), agent (claude|codex|opencode),
#   rep, stratum (komponenta|kompozicija), ds, denom (ds + ds_invalid + native_ui + local + other_lib + unknown),
#   build_ok, lpips, axe_serious_critical
#
# Primary model (protocol draft 6.1): binomial GLMM on the counts (ds of denom), logit link,
#   condition x system x agent + stratum, random intercept and random condition slope by task.
#   Overdispersion: observation-level random effect (1 | run_id); if it does not converge, beta-binomial (glmmTMB).
# Test of H1: main effect of condition averaged over systems and agents (emmeans, one-sided, alpha 0.05).

suppressPackageStartupMessages({ library(glmmTMB); library(emmeans) })

fit_primary <- function(d) {
  d <- within(d, { condition <- factor(condition, levels = c("none", "mcp", setdiff(unique(condition), c("none", "mcp"))))
                   system <- factor(system); agent <- factor(agent); stratum <- factor(stratum); task_id <- factor(task_id)
                   run_id <- factor(run_id) })
  d <- d[d$denom > 0, ]
  f <- cbind(ds, denom - ds) ~ condition * system * agent + stratum + (1 + condition | task_id) + (1 | run_id)
  m <- try(glmmTMB(f, family = binomial, data = d), silent = TRUE)
  ok <- !inherits(m, "try-error") && isTRUE(m$sdr$pdHess)
  if (!ok) {
    f2 <- cbind(ds, denom - ds) ~ condition * system * agent + stratum + (1 + condition | task_id)
    m <- glmmTMB(f2, family = betabinomial, data = d); attr(m, "fallback") <- "beta-binomial"
  } else attr(m, "fallback") <- "binomial + OLRE"
  m
}

h1_test <- function(m) {
  emm <- emmeans(m, ~ condition, type = "response")            # averaged over system, agent, stratum (equal weights)
  ct <- contrast(emmeans(m, ~ condition), method = list("mcp - none" = c(-1, 1, rep(0, nlevels(m$frame$condition) - 2))))
  s <- summary(ct, infer = c(TRUE, TRUE), side = ">", level = 0.95)   # one-sided, H1: mcp > none
  list(means = summary(emm), contrast = s,
       by_system = summary(contrast(emmeans(m, ~ condition | system), "revpairwise"), infer = TRUE),
       by_agent = summary(contrast(emmeans(m, ~ condition | agent), "revpairwise"), infer = TRUE))
}

simulate_runs <- function(n_task = 36, reps = 3, b_mcp = 0.6, sd_task = 1.0, sd_slope = 0.4, sd_run = 0.5,
                          mean_denom = 20, seed = 42) {
  set.seed(seed)
  tasks <- data.frame(task_id = c(paste0("C", 1:n_task), paste0("H", 1:n_task)), system = rep(c("carbon", "hds"), each = n_task),
                      stratum = rep(c(rep("kompozicija", 5), rep("komponenta", n_task - 5)), 2))
  tasks$u0 <- rnorm(nrow(tasks), 0, sd_task); tasks$u1 <- rnorm(nrow(tasks), 0, sd_slope)
  g <- expand.grid(task_id = tasks$task_id, condition = c("none", "mcp"), agent = c("claude", "codex", "opencode"), rep = 1:reps,
                   stringsAsFactors = FALSE)
  d <- merge(g, tasks, by = "task_id")
  eta <- 0.3 + ifelse(d$system == "hds", -0.8, 0) + c(claude = 0.3, codex = 0, opencode = -0.6)[d$agent] +
         (d$condition == "mcp") * (b_mcp + ifelse(d$system == "hds", 0.3, 0) + d$u1) + d$u0 + rnorm(nrow(d), 0, sd_run)
  d$denom <- rpois(nrow(d), mean_denom) + 1; d$ds <- rbinom(nrow(d), d$denom, plogis(eta))
  d$run_id <- seq_len(nrow(d)); d
}

# Power for H1 by simulation (protocol draft 6.5): parameters come from the pilot fit.
power_h1 <- function(nsim = 200, ...) {
  p <- replicate(nsim, {
    d <- simulate_runs(seed = sample.int(1e8, 1), ...)
    m <- try(fit_primary(d), silent = TRUE)
    if (inherits(m, "try-error")) NA else h1_test(m)$contrast$p.value
  })
  c(power = mean(p < 0.05, na.rm = TRUE), failed = sum(is.na(p)), nsim = nsim)
}
