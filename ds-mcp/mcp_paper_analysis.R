# INFOTEH 2027, paper 2 (MCP experiment): all pre-specified analyses of protocol v1.0 (sections 5 and 6), tables and figures.
# DRAFT 0.1, 18 December 2026 (Claude). Tested on simulated data only (simulate_main()). Real run after postprocess.py:
#   Rscript mcp_paper_analysis.R results/main_runs.csv results/main_runs_elements.csv out_dir
# Inputs: the two tables of postprocess.py (one row per run; one row per JSX element). Nothing else is read.
# Sources mcp_analysis.R (fit_primary, h1_test) from the same folder.

suppressPackageStartupMessages({ library(glmmTMB); library(emmeans); library(ggplot2) })
args_file <- if (sys.nframe() == 0) sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE)) else NULL
here <- if (length(args_file)) dirname(normalizePath(args_file)) else getOption("mcp.here", ".")
source(file.path(here, "mcp_analysis.R"))

AGENT_LAB <- c(claude = "A1 Claude Code", codex = "A2 Codex CLI", opencode = "A3 opencode + qwen4")
SYS_LAB <- c(carbon = "Carbon", hds = "HDS")
COND_LAB <- c(none = "No MCP", mcp = "MCP")
DENOM_CLASSES <- c("ds", "ds_invalid", "native_ui", "local", "other_lib", "unknown")
# DEVIATIONS.md, 19 Dec 2026: A3 stopped by the rule of protocol 3.1 after 36 runs. Confirmatory models use A1 and A2 only;
# the A3 runs are reported descriptively (a3_descriptive) and in the run flow, manipulation check and cost.
CONFIRM_AGENTS <- c("claude", "codex")
a3_descriptive <- function(d) {
  x <- primary_set(d[d$agent == "opencode", ])
  if (!nrow(x)) return(NULL)
  x$share <- x$ds / x$denom
  s <- aggregate(share ~ condition + system, x, function(v) c(n = length(v), mean = mean(v), median = median(v)))
  do.call(data.frame, s)
}

# ---------- data ----------
read_runs <- function(path) {
  d <- read.csv(path, stringsAsFactors = FALSE)
  d$usage_limit_hit <- as.logical(d$usage_limit_hit); d$build_ok <- as.logical(d$build_ok); d$parse_ok <- as.logical(d$parse_ok)
  d <- d[!d$usage_limit_hit, ]                       # a usage-limit run is not a result (protocol 2.0); counted in flow()
  d$denom <- as.numeric(d$denom); d$ds <- as.numeric(d$ds)
  d$condition <- factor(d$condition, levels = c("none", "mcp"))   # contrasts read "mcp - none"
  d
}

flow <- function(raw_path) {                         # counts for the run-flow table (protocol 6.2)
  r <- read.csv(raw_path, stringsAsFactors = FALSE); r$usage_limit_hit <- as.logical(r$usage_limit_hit)
  ok <- r[!r$usage_limit_hit, ]
  agg <- function(x) c(runs = nrow(x), timeouts = sum(x$timeout %in% c(TRUE, "True")), build_ok = sum(x$build_ok %in% c(TRUE, "True")),
                       parse_ok = sum(x$parse_ok %in% c(TRUE, "True")), denom_pos = sum(as.numeric(x$denom) > 0, na.rm = TRUE),
                       in_primary = sum(x$parse_ok %in% c(TRUE, "True") & as.numeric(x$denom) > 0, na.rm = TRUE))
  out <- do.call(rbind, lapply(split(ok, list(ok$agent, ok$condition), drop = TRUE), agg))
  attr(out, "usage_limit_runs") <- sum(r$usage_limit_hit); out
}

primary_set <- function(d) d[d$parse_ok & !is.na(d$denom) & d$denom > 0, ]

# ---------- H1, H2 (6.1) ----------
h2_test <- function(m, d) {                          # LRT of condition x system (and its 3-way term) against the full model
  d <- within(d, { condition <- factor(condition, levels = c("none", "mcp")); system <- factor(system); agent <- factor(agent)
                   stratum <- factor(stratum); task_id <- factor(task_id); run_id <- factor(run_id) })
  d <- d[d$denom > 0, ]
  f_red <- update(formula(m), . ~ . - condition:system - condition:system:agent)
  fam <- if (identical(attr(m, "fallback"), "beta-binomial")) betabinomial else binomial
  red <- glmmTMB(f_red, family = fam, data = d)
  a <- anova(red, m); list(lrt = a, chisq = a$Chisq[2], df = a$`Chi Df`[2], p = a$`Pr(>Chisq)`[2])
}

cell_means <- function(m) {                          # estimated share for each condition, system and agent (response scale)
  s <- as.data.frame(summary(emmeans(m, ~ condition | system * agent, type = "response"), infer = TRUE))
  names(s)[names(s) %in% c("prob", "response")] <- "share"; s
}

# ---------- secondary outcomes ----------
lpips_model <- function(d) {                         # 5.2: LPIPS, lower = more similar
  x <- d[!is.na(d$lpips_alex), ]
  m <- glmmTMB(lpips_alex ~ condition * system * agent + stratum + (1 | task_id), data = x)
  list(n = nrow(x), contrast = summary(contrast(emmeans(m, ~ condition), "revpairwise"), infer = TRUE),
       by_system_agent = summary(contrast(emmeans(m, ~ condition | system * agent), "revpairwise"), infer = TRUE))
}

axe_model <- function(d) {                           # 5.4: run with no critical and no serious violation
  x <- d[!is.na(d$axe_critical), ]; x$clean <- as.integer(x$axe_critical + x$axe_serious == 0)
  m <- glmmTMB(clean ~ condition * system * agent + stratum + (1 | task_id), family = binomial, data = x)
  list(n = nrow(x), share = aggregate(clean ~ condition + system + agent, x, mean),
       contrast = summary(contrast(emmeans(m, ~ condition), "revpairwise", type = "response"), infer = TRUE))
}

element_model <- function(e, top = 15) {             # 5.3: element is ds (yes/no), elements of the denominator classes
  x <- e[e$class %in% DENOM_CLASSES, ]; x$is_ds <- as.integer(x$class == "ds")
  x$condition <- factor(x$condition, levels = c("none", "mcp"))
  tab <- sort(table(x$element), decreasing = TRUE); keep <- names(tab)[seq_len(min(top, length(tab)))]
  x$element_type <- factor(ifelse(x$element %in% keep, x$element, "other"))
  m <- glmmTMB(is_ds ~ condition * system * agent + element_type + stratum + (1 | task_id / run_id), family = binomial, data = x)
  list(n_elements = nrow(x), n_runs = length(unique(x$run_id)),
       contrast = summary(contrast(emmeans(m, ~ condition), "revpairwise", type = "response"), infer = TRUE), data = x)
}

manipulation <- function(d) {                        # 6.3
  mcp <- d[d$condition == "mcp", ]; none <- d[d$condition == "none", ]
  list(mcp_no_call = aggregate(I(mcp_calls == 0) ~ agent + system, mcp, mean),
       mcp_calls_median = aggregate(mcp_calls ~ agent + system, mcp, median),
       none_with_calls = sum(none$mcp_calls > 0, na.rm = TRUE))
}

cost <- function(d) {                                # 10a.4: time and tokens per run
  d$tokens_total <- rowSums(d[, c("tok_new_input", "tok_cached_input", "tok_output")], na.rm = FALSE)
  aggregate(cbind(agent_seconds, tokens_total) ~ agent + condition, d, median)
}

sensitivity <- function(d) {                         # 6.2
  list(build_ok_only = h1_test(fit_primary(d[d$build_ok, ]))$contrast,
       repeat1_only = h1_test(fit_primary(d[d$rep == 1, ]))$contrast)
}

# ---------- quick-check figures only (the paper figures come from figstyle/make_figures.py) ----------
theme_paper <- function(base = 8) theme_bw(base_size = base, base_family = "serif") +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(), strip.background = element_rect(fill = "grey92", colour = NA),
        legend.position = "top", legend.title = element_blank(), plot.margin = margin(2, 4, 2, 2))

fig_main <- function(cm, path) {                     # Fig. 2: estimated share with 95% CI, no MCP vs MCP, 2 systems x 3 agents
  cm$condition <- factor(COND_LAB[as.character(cm$condition)], levels = COND_LAB)
  cm$agent <- factor(AGENT_LAB[as.character(cm$agent)], levels = AGENT_LAB); cm$system <- factor(SYS_LAB[as.character(cm$system)], levels = SYS_LAB)
  p <- ggplot(cm, aes(condition, share, group = 1)) + geom_line(colour = "grey55", linewidth = 0.4) +
    geom_errorbar(aes(ymin = asymp.LCL, ymax = asymp.UCL), width = 0.12, linewidth = 0.4) +
    geom_point(aes(shape = condition), size = 1.8, fill = "white") + scale_shape_manual(values = c(21, 16), guide = "none") +
    facet_grid(system ~ agent) + scale_y_continuous("Share of real design-system components", limits = c(NA, 1)) + xlab(NULL) + theme_paper()
  ggsave(path, p, width = 7.16, height = 3.0, device = cairo_pdf); p
}

fig_cost <- function(d, path) {                      # Fig. 3: agent time and tokens per run, by agent and condition
  d$tokens_total <- (d$tok_new_input + d$tok_cached_input + d$tok_output) / 1000
  long <- rbind(data.frame(agent = d$agent, condition = d$condition, what = "Agent time (s)", v = d$agent_seconds),
                data.frame(agent = d$agent, condition = d$condition, what = "Tokens per run (thousands)", v = d$tokens_total))
  long <- long[!is.na(long$v) & long$v > 0, ]
  long$agent <- factor(AGENT_LAB[long$agent], levels = AGENT_LAB); long$condition <- factor(COND_LAB[long$condition], levels = COND_LAB)
  p <- ggplot(long, aes(agent, v, fill = condition)) + geom_boxplot(outlier.size = 0.4, linewidth = 0.3, width = 0.6) +
    scale_fill_manual(values = c("white", "grey55")) + scale_y_log10() + facet_wrap(~ what, scales = "free_y") +
    xlab(NULL) + ylab(NULL) + theme_paper() + theme(axis.text.x = element_text(angle = 15, hjust = 1))
  ggsave(path, p, width = 7.16, height = 2.4, device = cairo_pdf); p
}

fig_elements <- function(x, path, top = 12) {        # Fig. 4: share of ds by element type, condition and system
  x <- x[x$element_type != "other", ]
  s <- aggregate(is_ds ~ element_type + condition + system, x, mean); n <- aggregate(is_ds ~ element_type + system, x, length)
  s$condition <- factor(COND_LAB[as.character(s$condition)], levels = COND_LAB); s$system <- factor(SYS_LAB[as.character(s$system)], levels = SYS_LAB)
  ord <- names(sort(tapply(n$is_ds, n$element_type, sum), decreasing = FALSE)); s$element_type <- factor(s$element_type, levels = ord)
  p <- ggplot(s, aes(condition, element_type, fill = is_ds)) + geom_tile(colour = "white") +
    geom_text(aes(label = sprintf("%.0f", 100 * is_ds), colour = is_ds > 0.55), size = 2.3, family = "serif") +
    scale_colour_manual(values = c("black", "white"), guide = "none") +
    scale_fill_gradient("Real components (%)", low = "grey95", high = "grey15", limits = c(0, 1), labels = function(v) 100 * v) +
    facet_wrap(~ system) + xlab(NULL) + ylab("Element written by the agent") + theme_paper() +
    theme(legend.position = "right", legend.title = element_text(size = 7), panel.grid = element_blank())
  ggsave(path, p, width = 3.5, height = 3.2, device = cairo_pdf); p
}

# ---------- addendum v1.1 section 8: pre-specified secondary analyses of A1 and A2 (written 19 Dec 2026, before any analysis by condition) ----------
contrast_two_sided <- function(m, level = 0.95) {
  ct <- contrast(emmeans(m, ~ condition), method = list("mcp - none" = c(-1, 1)))
  summary(ct, infer = c(TRUE, TRUE), level = level)
}
invented_components <- function(p) {                 # 8.1: ds_invalid / (ds + ds_invalid)
  x <- p; x$ds_invalid <- as.numeric(x$ds_invalid); n_left_out <- sum(x$ds + x$ds_invalid == 0, na.rm = TRUE)
  x <- x[!is.na(x$ds_invalid) & x$ds + x$ds_invalid > 0, ]
  y <- x; y$ds <- x$ds_invalid; y$denom <- x$ds + x$ds_invalid   # reuse the primary model structure on (invented, real)
  m <- fit_primary(y); ct <- contrast_two_sided(m)
  list(n = nrow(x), n_left_out = n_left_out, fallback = attr(m, "fallback"), contrast = ct, p = ct$p.value[1],
       share_runs_with_invented = aggregate(I(ds_invalid > 0) ~ condition + system + agent, x, mean),
       means = summary(emmeans(m, ~ condition | system * agent, type = "response")))
}
dose_response <- function(p) {                       # 8.2b: MCP runs only, slope of log(1 + calls)
  x <- p[p$condition == "mcp" & !is.na(p$mcp_calls), ]
  x <- within(x, { system <- factor(system); agent <- factor(agent); stratum <- factor(stratum); task_id <- factor(task_id); run_id <- factor(run_id) })
  f <- cbind(ds, denom - ds) ~ log1p(mcp_calls) + system + agent + stratum + (1 | task_id) + (1 | run_id)
  m <- try(glmmTMB(f, family = binomial, data = x), silent = TRUE); fb <- "binomial + OLRE"
  if (inherits(m, "try-error") || !isTRUE(m$sdr$pdHess)) {
    m <- glmmTMB(update(f, . ~ . - (1 | run_id)), family = betabinomial, data = x); fb <- "beta-binomial"
  }
  co <- summary(m)$coefficients$cond["log1p(mcp_calls)", ]
  ci <- co["Estimate"] + c(-1, 1) * qnorm(0.975) * co["Std. Error"]
  list(n = nrow(x), fallback = fb, slope = unname(co["Estimate"]), se = unname(co["Std. Error"]), ci = unname(ci), p = unname(co["Pr(>|z|)"]))
}
used_server <- function(p) {                         # 8.2c: MCP runs with at least 1 call against all no-MCP runs (descriptive)
  x <- p[p$condition == "none" | (p$condition == "mcp" & p$mcp_calls >= 1), ]
  m <- fit_primary(x); list(n = nrow(x), n_mcp_no_call = sum(p$condition == "mcp" & p$mcp_calls == 0), contrast = contrast_two_sided(m))
}
equivalence_h1 <- function(m, delta = 0.30) {        # 8.3: TOST at +/- 0.30 log odds, 90% interval
  ct <- contrast(emmeans(m, ~ condition), method = list("mcp - none" = c(-1, 1)))
  ci90 <- summary(ct, infer = c(TRUE, FALSE), level = 0.90)
  tost <- summary(test(ct, delta = delta, side = "equivalence"))
  lo <- ci90[[grep("LCL$", names(ci90))[1]]]; hi <- ci90[[grep("UCL$", names(ci90))[1]]]
  list(ci90 = ci90, tost = tost, inside = lo > -delta & hi < delta)
}
secondary_all <- function(p, m) {
  inv <- invented_components(p); dr <- dose_response(p)
  holm <- p.adjust(c(invented = inv$p, dose_response = dr$p), method = "holm")
  list(invented = inv, dose_response = dr, holm = holm, used_server = used_server(p), equivalence = equivalence_h1(m))
}

# ---------- run all ----------
run_all <- function(runs_csv, elements_csv, out) {
  dir.create(out, showWarnings = FALSE, recursive = TRUE)
  fl <- flow(runs_csv); write.csv(fl, file.path(out, "flow.csv"))
  d_all <- read_runs(runs_csv); d <- d_all[d_all$agent %in% CONFIRM_AGENTS, ]; p <- primary_set(d)
  m <- fit_primary(p); h1 <- h1_test(m); h2 <- h2_test(m, p); cm <- cell_means(m)
  res <- list(fallback = attr(m, "fallback"), n_primary = nrow(p), usage_limit_runs = attr(fl, "usage_limit_runs"),
              h1 = h1$contrast, h1_by_system = h1$by_system, h1_by_agent = h1$by_agent, h2 = h2[c("chisq", "df", "p")])
  write.csv(cm, file.path(out, "cell_means.csv"), row.names = FALSE)
  res$sensitivity <- sensitivity(p); res$manipulation <- manipulation(d_all); res$cost <- cost(d_all)
  res$a3_descriptive <- a3_descriptive(d_all); if (!is.null(res$a3_descriptive)) write.csv(res$a3_descriptive, file.path(out, "a3_descriptive.csv"), row.names = FALSE)
  res$lpips <- lpips_model(d); res$axe <- axe_model(d)
  res$secondary <- secondary_all(p, m)   # addendum v1.1 section 8
  e <- read.csv(elements_csv, stringsAsFactors = FALSE); e <- e[e$agent %in% CONFIRM_AGENTS, ]; el <- element_model(e); res$element <- el[c("n_elements", "n_runs", "contrast")]
  # Figures: drawn by ~/design-systems-t2/figstyle/make_figures.py from cell_means.csv, the run table and the element table
  # (WRITING-RULES.md: Inter, one size 7 pt, colour variant B). The ggplot functions above stay only as a quick check.
  saveRDS(res, file.path(out, "results.rds")); capture.output(print(res), file = file.path(out, "results.txt"))
  invisible(res)
}

# ---------- simulated tables in the format of postprocess.py (for the test only) ----------
simulate_main <- function(out, seed = 42) {
  d <- simulate_runs(seed = seed, mean_denom = 8); set.seed(seed)
  tid <- as.character(d$task_id); d$task_id <- ifelse(substr(tid, 1, 1) == "C", sprintf("S-C-%02d", as.integer(substring(tid, 2))), sprintf("S-H-%02d", as.integer(substring(tid, 2))))
  d$run_id <- sprintf("%s__%s__%s__%s__r%d__sim%04d", d$task_id, d$system, d$condition, d$agent, d$rep, seq_len(nrow(d)))
  n <- nrow(d); d$usage_limit_hit <- FALSE; d$build_ok <- runif(n) > 0.05; d$parse_ok <- runif(n) > 0.02; d$timeout <- runif(n) < 0.03
  d$agent_seconds <- round(exp(c(claude = 2.7, codex = 3.4, opencode = 5.7)[d$agent] + rnorm(n, 0, 0.5) + 0.1 * (d$condition == "mcp")), 1)
  d$tok_new_input <- round(exp(rnorm(n, 9, 0.4))); d$tok_cached_input <- round(exp(rnorm(n, 10.5, 0.6))); d$tok_output <- round(exp(rnorm(n, 7, 0.5)))
  d$ds_invalid <- rbinom(n, pmax(d$denom - d$ds, 0), ifelse(d$condition == "mcp", 0.05, 0.12))
  d$mcp_calls <- ifelse(d$condition == "mcp", rpois(n, c(claude = 1.5, codex = 3, opencode = 8)[d$agent]), 0)
  d$lpips_alex <- pmin(pmax(rnorm(n, 0.35 - 0.03 * (d$condition == "mcp"), 0.1), 0), 1)
  d$axe_critical <- rpois(n, 0.3); d$axe_serious <- rpois(n, 0.5)
  rows <- d; rows$ds <- d$ds; rows$denom <- d$denom
  write.csv(rows, file.path(out, "sim_main_runs.csv"), row.names = FALSE)
  el <- c("Button", "TextInput", "Select", "Checkbox", "Modal", "Tabs", "Link", "Notification", "Tag", "Search", "Header", "Accordion", "Card", "Toggle", "Table", "Breadcrumb")
  e <- do.call(rbind, lapply(seq_len(n), function(i) {
    k <- d$denom[i]; ds <- d$ds[i]
    data.frame(run_id = d$run_id[i], task_id = d$task_id[i], system = d$system[i], stratum = d$stratum[i], condition = d$condition[i],
               agent = d$agent[i], rep = d$rep[i], file = "App.tsx", line = seq_len(k), element = sample(el, k, TRUE, prob = 16:1),
               class = c(rep("ds", ds), sample(c("native_ui", "local", "ds_invalid"), k - ds, TRUE, prob = c(.7, .2, .1))), origin = "")
  }))
  write.csv(e, file.path(out, "sim_main_runs_elements.csv"), row.names = FALSE)
  c(file.path(out, "sim_main_runs.csv"), file.path(out, "sim_main_runs_elements.csv"))
}

if (sys.nframe() == 0) {
  a <- commandArgs(TRUE)
  if (length(a) == 3) run_all(a[1], a[2], a[3]) else stop("usage: Rscript mcp_paper_analysis.R runs.csv elements.csv out_dir")
}
