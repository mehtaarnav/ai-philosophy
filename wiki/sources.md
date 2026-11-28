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
