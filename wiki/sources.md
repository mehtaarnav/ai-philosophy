# Source register

## Repository evidence (immutable historical inputs)
- R01 [Original Deep Research report, recovered text](../research-archive/original-deep-research-report.md); original rendered report, not backing JSON.
- R02 [Conversation archive](../research-archive/AI_Philosophy_Research_Chat_Archive.txt); phases II–XV reconstructed, later text detailed, not exact full transcript.
- R03 [Phase inventory](../research/INDEX.md); historical summaries and scope.
- R04 [Numerical results](../data/reproduction-results.json), [independent results](../data/independent-results.json), [audit](../audit/STATUS.md), [Lean verification](../audit/lean-verification.md). Executed prior reproduction, limited to exact checks.
- R05 [Recovered verification coupling notes](../raw/2026-11-28-verification-coupling-notes.md); reconstruction, not verbatim. Original package [verification_coupling_audit.zip](../raw/verification_coupling_audit.zip) SHA256 40f290bc364c585ff155f68d834081288e26aa0f83aa4e81603ce4281111d73f.
- R06 [Recovered counterfactual coherence report](../raw/2026-11-28-counterfactual-coherence.md); text of original report from conversation file. Original package [counterfactual_coherence.zip](../raw/counterfactual_coherence.zip) SHA256 521220002eb3021bca35d7d6c0fa7149b0c6aec714ae0d4b5f3a715f83e7586c.
- R07 [Historical URL inventory](../literature/archived-urls.md), [original report sources](../literature/original-report-sources.md), [targeted checks](../literature/verified-core.md). Link lists, not all sources independently verified.

## External references and relevance
- S01 [Corral paper](https://arxiv.org/abs/2604.18805); original scientific reasoning methodology. [Current source repository](https://github.com/lamalab-org/corral) and [v4 README](https://github.com/lamalab-org/corral/tree/main/tasks/resistor_network) directly inspected; scoring changed. [700-trial CSV](https://github.com/lamalab-org/corral/blob/main/reports/resistor_network/full/trials.csv) directly inspected, blob b3238e378f05441f7d93fc00a016b9a32411fd73. See [scientific cases](scientific-cases.md).
- S02 [Agentic AI Scientists Are Not Built for Autonomous Scientific Discovery](https://arxiv.org/abs/2605.08956); earlier discussion of mutable epistemic states/verifiers; recheck version before relying on detailed claims.
- S03 [Kirsh & Maglio, epistemic and pragmatic action](https://doi.org/10.1207/s15516709cog1804_1); establishes prior epistemic-action framing.
- S04 [Krenn & Champion, Philosophy of Autonomous Science](https://www.amacad.org/publication/daedalus/philosophy-autonomous-science-ten-questions-coming-age-artificial-scientists); scope of scientific autonomy and understanding.
- S05 [Angel & Spinka, simultaneous coupling](https://arxiv.org/abs/1903.00632); known incompatibility of all pairwise maximal agreements.
- S06 [Acín et al., hypergraph contextuality](https://arxiv.org/abs/1212.4084); classical model feasibility and graph structure; overlaps stable-set characterization.
- S07 [Altschuler & Boix-Adserà, multimarginal optimization](https://arxiv.org/abs/2012.05398); related hardness, exact restricted reduction priority not established.
- S08 [Darwiche & Pearl, iterated belief revision](https://ftp.cs.ucla.edu/pub/stat_ser/R202.pdf); belief state richer than current beliefs.
- S09 [Everitt et al., self-modification](https://arxiv.org/abs/1605.03142); normative stability background.
- S10 [Pettigrew, value of information](https://philarchive.org/archive/PETTAG-5); epistemic decision-theoretic background.
- S11 [Bastounis et al., Navier–Stokes lost in translation](https://arxiv.org/abs/2610.08144); prior case study, full source/proof must be rechecked for new claims.
- S12 [Karpathy, LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f); directly read for implementation. This is infrastructure, not philosophy research evidence.

The references above reflect prior investigations and this ingest. Apart from directly inspected materials explicitly noted, this is not a fresh complete reading or bibliographic priority adjudication. Preserve source-specific uncertainty.

- S13 [Wang and Buehler, self-revising discovery systems, v2](https://arxiv.org/html/2606.01444v2), directly inspected Definition 6, Propositions 4/8 and HEA case. [Pinned input table](https://github.com/lamm-mit/scienceclaw/blob/38b2f681e87272cd505c9b2671760fc3729756c2/categoryscienceclaw/HEA/hea_fcgr_summary_clean.csv); independent audit in C14–C15.
- S14 [Seifi et al. (2015)](https://doi.org/10.1007/s11837-015-1563-9), publisher abstract directly read; already notes stress-ratio-sensitive slopes. Full paywalled text not inspected.
- S15 [Barrett & Halvorson, Morita Equivalence](https://arxiv.org/abs/1506.04675), prior art for adding sorts without increasing theoretical content; bibliographic/abstract check, not complete reading.

## Empty-stadium home-advantage literature (Phase XXI)

- S23 [Leitner, Daumann, Follert & Richlan (2023), Management Review Quarterly 73:605-633](https://link.springer.com/article/10.1007/s11301-021-00254-5), systematic review concluding most studies find significant HA decline; abstract and excerpts inspected, not full text.
- S24 [Benz & Lopez (2023), AStA Advances in Statistical Analysis 107:205-232](https://link.springer.com/article/10.1007/s10182-021-00413-9), bivariate Poisson, 17 leagues, "very mixed" results; abstract/summary inspected.
- S25 [Leitner & Richlan (2021), Frontiers in Sports and Active Living](https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2021.720488/full), referees in ghost games; HA "vanished" in 2019/20 ghost games vs 2018/19 cross-season comparison; directly read (HTML).
- S26 [Fischer & Haucap (2021), Journal of Sports Economics 22(8):982-1008](https://journals.sagepub.com/doi/10.1177/15270025211026552), German ghost games; significant decline only for Bundesliga 1. Abstract inspected; full text not read.
- S27 Bryson, Dolton, Reade, Schreyer & Singleton (2021), "Causal effects of an absent crowd on performances and refereeing decisions during COVID-19", Economics Letters 109664. No robust outcome effect; citation verified via reference lists (S23, S26), original not directly read.
- S28 Hill & Van Yperen (2021), "Losing the home field advantage when playing behind closed doors during COVID-19: change or chance?"; Spain/Italy/England maintain HA without fans, Germany flips; citation verified via S23, details from secondary sources only.
- S29 Scoppa (2021), "Social Pressure in the Stadiums: Do Agents Change Behavior without Crowd Support?", Journal of Behavioral and Experimental Economics; ~0.1 points per game effect; citation verified via S23/S26 reference lists, original not directly read.
- S29b [Fischer & Haucap (2022), Kyklos 75(1)](https://onlinelibrary.wiley.com/doi/full/10.1111/kykl.12291), German HA recovery in 2020/21 interpreted as psychological habituation; directly relevant prior art for the episode-specificity finding; abstract and excerpts inspected.
- S30 [arXiv 2411.12509](https://arxiv.org/abs/2411.12509) and its [independent review at pith.science](https://pith.science/paper/2411.12509); Bundesliga HA recovery 2020/21; review notes the 2019/20 effect loses significance under match fixed effects. Directly read (HTML/abstract).
- S31 ["No Home Bias in Ghost Games" (2021)](https://www.researchgate.net/publication/357850675_No_Home_Bias_in_Ghost_Games), EPL 83 ghost games vs same 83 fixtures with fans, home advantage disappears; conflicting with the present E0 within-season null; abstract inspected, authorship not confirmed.
- S32 [xgabora/Club-Football-Match-Data](https://github.com/xgabora/Club-Football-Match-Data), raw match dataset used for all Phase XXI computations; integrity checks in the phase document.
## Added 2026-11-28 (prior-art sweeps and Phase XX)

- S16 [Epistemic Sybil Resistance: Multiplying AI Agents Without Multiplying Evidence](https://arxiv.org/abs/2609.01873); provenance DAGs, data-processing inequality, Blackwell, dependence-aware aggregation. Occupies the provenance-adjusted-evidence program. Abstract-level inspection; full text not read.
- S17 [Provenance-Aware Belief Updating in Human-AI Feedback Loops](https://arxiv.org/abs/2610.13008); LQET framework. Abstract-level inspection.
- S18 [Adaptive experimentation under misspecification detection](https://arxiv.org/abs/2611.07529); detect-vs-diagnose in sequential design. Abstract-level inspection; closest neighbor to C16.
- S19 [Cerreia-Vioglio, Hansen, Maccheroni, Marinacci, decision theory under misspecification](https://restud.com), Review of Economic Studies 2026; plus Guarda & Montiel Olea, endogenous misspecification. Abstract-level inspection; robust-Bayes prior art for T2.
- S20 [Benavoli, Facchini, Zaffalon, quantum mechanics from bounded coherence](https://arxiv.org/abs/1903.04406) and [computation-theoretic aspects](https://arxiv.org/abs/1902.03513); occupies "coherence is a computational resource".
- S21 "All rationality is bounded" (Synthese 2026); occupied with the 2026 LLM Dutch-book/incoherence-certificate cluster: [arXiv 2610.21567](https://arxiv.org/abs/2610.21567), [arXiv 2609.33209](https://arxiv.org/abs/2609.33209), [arXiv 2605.30335](https://arxiv.org/abs/2605.30335).
- S22 [De Bona & Finger, Measuring inconsistency in probabilistic logic: rationality postulates and Dutch book interpretation](https://www.sciencedirect.com/science/article/pii/S0004370215000922) (Artificial Intelligence, 2015); distance-based and Dutch-book incoherence measures coincide, LP-computable. Abstract-level inspection; the frequently cited companion "Linear programs for measuring inconsistency in probabilistic logics" (KR 2014) not separately verified.
Sources S16–S22 refer to the detection-value phase; independent HEA sources formerly using S16–S20 are now S37–S41. See the integration crosswalk.

## Phase XXII (Taste-Bench hindsight evaluation)

- S33 [Pan et al., The Tasteful Agent: Measuring and Improving Taste in Long-Horizon Tasks](https://arxiv.org/abs/2609.25804), v2 LaTeX e-print downloaded and read in full (body, appendices A-G, generated tables, human-review macros) 2026-11-28; all quoted prompts verbatim from source.
- S34 [wbopan/tastebench](https://github.com/wbopan/tastebench), released evaluation harness cloned and inspected (protocol v1, scoring, per-model summary.json for all 14 models including joint two-order outcomes and position-choice counts; no per-item or per-horizon data released).
- S35 [wenbopan/taste-bench dataset card](https://huggingface.co/datasets/wenbopan/taste-bench), public README inspected; dataset gated (HTTP 401 without token), item-level data NOT accessed. All quantitative analysis rests on published tables, which were recomputed. Gating re-confirmed 2026-11-28 via Hub API and datasets-server rows API; the external label-stability issue (wbopan/tastebench#1, opened 2026-10-17) remains open with no comments.
- S36 [metr-evals/malt-public](https://huggingface.co/datasets/metr-evals/malt-public), METR MALT transcript release cited by S33 as the research-trajectory source; not accessed this session.

## HEA evidence recovery (integrated from independent branch)

- S37 [ASTM E647-24](https://www.astm.org/e0647-24.html), public scope/significance sections inspected; growth-rate data, loading conditions and implications for component-life applications.
- S38 [Damelin, Ragozin and Werman](https://arxiv.org/abs/1812.02302), best uniform affine approximation of a convex function on a simplex. Public theorem summary inspected; C21 gives a self-contained one-dimensional proof.
- S39 [Jan Kohout](https://www.gruppofrattura.it/ocs/index.php/esis/ECF17/paper/download/6513/3132), reparameterization of Paris law at reference stress, checked against text; correlation-reduction objective differs from fixed-path worst-case life width.
- S40 [Probabilistic fatigue life prediction for welded joints](https://pmc.ncbi.nlm.nih.gov/articles/PMC7412069/), checked log-linear regression and propagation of slope/scale uncertainty through a Paris life integral.
- R08 [Paris decision certificate](../raw/2026-11-28-paris-decision-certificate.md), [synthetic numerical replay](../experiments/paris_decision_certificate.mjs) and [recorded outputs](../data/paris-decision-certificate.json).
- S41 [Chen et al., HEA fatigue workbook](https://archive.materialscloud.org/records/8qm08-ty469), both FCGR sheets parsed from checksum-verified workbook; [dataset paper](https://www.nature.com/articles/s41597-022-01368-5).
- R09 [HEA curve recovery and observed witnesses](../raw/2026-11-28-hea-curve-recovery.md) and [replay from workbook](../experiments/hea_curve_recovery.py).

## Covariance campaign Stage 1 (2026-12-14)

- S42 [Heng Guo, Counterexamples to negative correlation in the random-cluster model for 0 <= q < 1](https://hexagonmath.org/2611.01368v1) (Hexagon preprint 2611.01368v1, 2026), full PDF read; the preprint's own provenance note states AI-generated content not checked by any human, which motivated the independent exact verification in C23. All printed constants quoted in C23 were recomputed exactly, not trusted.
- R10 [Stage-1 raw analysis](../raw/2026-12-14-guo-witness-stage1.md); code in `mehtaarnav/arboreal-gas-correlation`, `stage1/` directory, branch `vibe/stage1-guo-calibration-cf3758`, commit `511a9dc` (push blocked at session scope; hash recorded as provenance).

## Covariance campaign Stage 2 (2026-12-17)

- S43 [E. Çiçeksiz, V. Ravichandran, Negative Correlation for Forests and the q<1 Random-Cluster Model](https://arxiv.org/abs/2610.00549) (arXiv:2610.00549, 2026), abstract and statement-level content read; Lemma 3.1, Prop 3.2 and Cor. 3.3 used as the prior-art boundary for L1, Thms 1.4-1.5 for the large-fugacity boundary.
- S44 [Physics Commons, frontier-arboreal-gas-correlation solution #782 (Bo Chen)](https://physicscommons.org) — negative covariance whenever the marked endpoints form a vertex cover, arbitrary non-bipartite core, unbounded size; boundary condition for witness search.
- R11 [Stage-2 raw analysis and research ledger](../raw/2026-12-17-fp63-stage2-structural.md); exact code in [experiments/fp63_stage2](../experiments/fp63_stage2/README.md) (self-contained, `fractions.Fraction`).
