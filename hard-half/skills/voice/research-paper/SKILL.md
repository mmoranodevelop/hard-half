---
name: research-paper
description: >-
  Use when producing an IMRAD (or venue) manuscript: claim, evidence,
  limitation, methods that replicate, labelled confirmatory vs exploratory. Not
  source-to-competence, not a blog, not pr-faq.
license: MIT
---

# Research Paper

**IMRAD manuscript** (or the venue’s published permutation) + figures-as-claims + refs. Claim → evidence → limitation. Abstract is a structured miniature, not an ad. Methods = protocol-time information (ICMJE Jan 2026). Confirmatory vs exploratory **labelled** (Nature Registered Reports). Humans own every citation.

Method origin: ICMJE Recommendations (Jan 2026); Nature formatting + AI + Registered Reports; NeurIPS Paper Checklist; ICML 2026 CFP; ACL ARR. Science / Cell STAR = search-confirmed official pages (fetch blocked) — use those URLs, do not invent extra rules.

If they want a “how to publish” lecture: one paragraph then produce or stop.

## When to use

- Original research / Registered Report / ML conference paper
- Figures that must carry claims with *n*
- Venue kit: Nature reporting summary, Cell STAR, NeurIPS checklist, ICML impact, ARR Limitations

## When not to use

- Read sources until you can decide — [Source to Competence](../../week/source-to-competence/SKILL.md)
- Blog / op-ed / thought-leadership — [Thought Leadership Thesis](../thought-leadership-thesis/SKILL.md) / [Principal Brief](../../govern/principal-brief/SKILL.md)
- Future press release — [PR/FAQ](../../bet/pr-faq/SKILL.md)
- One test to run, not a manuscript — [Experiment Brief](../../bet/experiment-brief/SKILL.md)
- Builder spec — [PRD Spec](../prd-spec/SKILL.md)
- Literature review with no methods unless the venue’s survey/position track is named (ICML position = separate CFP)

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default. Claim + methods path exist | IMRAD (or venue perm) + figures + refs |
| **redline** | Draft with marketing abstract / missing *n* / results in Methods | Force labels, CIs, limitations |
| **refuse** | Fake refs; dual submission; LLM as author; unlabelled HARKing | Issues list. Stop |

## Hard rules

1. **Claim → evidence → limitation.** One primary claim (or a tight set). If it will not fit a Nature four-part summary or an ICMJE structured abstract, you do not have a paper yet.
2. **IMRAD is process, not decoration** (ICMJE). Introduction: no data or conclusions of *this* work. Methods: only what was known when the protocol was written; enough to replicate; software + version; eligibility; primary/secondary outcomes; **prespecified vs exploratory labelled**. Results: sequence **without interpretation**; exact *n*; define error bars; effect size + CI, not starred *p* alone. Discussion: meaning + limitations; do not repeat Results.
3. **Abstract matches the body.** ICMJE structured: context, purpose, procedures, main findings **with effect sizes**, conclusions, **important limitations**. Nature summary ≤ ~200 words, four parts, “Here we show,” aimed outside the discipline. No “novel / for the first time / unprecedented” (Nature Communications formatting).
4. **Figures are claims.** Legend: what is *depicted*, not the result, and **not methods** if a Methods section exists (Nature: < 300 words; initial-submission < 250). Exact *n*; error bars named (SD vs SEM). Science (search-confirmed): no “data not shown” for significant conclusions.
5. **NeurIPS Limitations:** **NA** = the paper has **no** limitation (almost never); **No** = limitations exist but are **undiscussed**. ACL ARR: Limitations section required (desk reject if missing). Do not omit.
6. **Refs:** Vancouver / ICMJE numbered in order of appearance. **Every non-result number is cited.** Open the DOI. No predatory journals. No invented AI refs. Chatbots **cannot be authors** (ICMJE; Nature Red; ICML). Disclose LLM use per venue. Prompt injection = desk reject (ICML/ARR).
7. **No dual submission / duplicate publication** (ICMJE III.D; COPE). Preprint ≠ dual pub if disclosed. Related overlapping manuscripts must be declared (Nature).
8. **Venue permutation — do not mix blindly.** Nature: summary → narrative → refs → legends → Methods online. Science/Cell: explicit IMRAD (Cell: STAR + Key Resources Table). NeurIPS/ICML: compressed 8–9 pp + checklist/impact after refs; appendices unlimited but claims stay in the main paper. Registered Report: Stage 1 locks intro/methods; Stage 2 adds results; exploratory in its own subsection and **must not carry conclusions alone**.
9. Trials: prospective registration (WHO ICTRP or ClinicalTrials.gov) at or before first consent (ICMJE). CONSORT **2025** (not 2010).
10. No fabricated data/citations. Humans accountable. Do not list ChatGPT as co-author.

## Intake

If **primary claim** and **methods path (how a stranger replicates)** are both missing after one round: issues list.

1. Primary claim in one sentence (load-bearing)
2. Confirmatory / registered / exploratory — label it (load-bearing)
3. *n* plan, outcomes, analysis, software; ethics/IRB if human
4. Venue (Nature / Science / Cell / NeurIPS / ICML / ARR / other)
5. Overlapping submissions / preprints — or “none”
6. Corresponding author; date; LLM use Y/N
7. Data/code path — or labelled restriction + another verification avenue

## Output shape

Copy the bundled template imrad-skeleton.md in this skill. Write Methods and figures before the abstract. Abstract last.

```
RESEARCH PAPER  |  [venue]  |  confirmatory / exploratory / mixed (labelled)
Title: [ ]     Corresponding: [ ]     Date: [ ]

ABSTRACT (miniature of the paper — numbers appear in the body)
INTRO     context + hypothesis. No results of this study.
METHODS   protocol-time only. Replicable. Prespecified vs exploratory.
RESULTS   evidence, no interpretation. Each figure = one claim + n.
DISCUSSION  meaning + limitations (NeurIPS: not NA unless truly none).
REFS      numbered; every non-result number cited; DOIs opened.
END-MATTER  contributions, COI, funding, data/code, ethics, venue checklist

ASK: [submit / register first / split exploratory]  Owner: [ ]  Date: [ ]
Holes: [ ]
```

## QA (must pass) — one-screen fail list

1. Not a marketing abstract. Not a blog. Not a PR/FAQ.
2. Exact *n* where statistics exist. Effect size + CI (or a labelled reason).
3. No uncited numbers. No AI-invented refs (DOI opened). LLM not an author.
4. Methods ≠ results. Legends ≠ methods (if Methods exist).
5. Confirmatory vs exploratory labelled. Exploratory does not carry the conclusions alone.
6. Limitations present. NeurIPS NA almost never. ARR Limitations not missing.
7. No dual submission. Related work declared. Venue checklist filled if required.
8. ASK + corresponding author + date.

If 1, 2, 3, 5, or 6 fail: do not ship.

## Escalate / stop

- Fake refs / LLM as author / dual submission → refuse.
- Missing *n* / starred *p* with no CI / unlabelled HARKing → issues list.
- “Summarise this field” → [Source to Competence](../../week/source-to-competence/SKILL.md).

## Related

- [Source to Competence](../../week/source-to-competence/SKILL.md) — consume, not produce
- [PRD Spec](../prd-spec/SKILL.md) — builders, not a manuscript
- [Experiment Brief](../../bet/experiment-brief/SKILL.md) — one test, not IMRAD
- [PR/FAQ](../../bet/pr-faq/SKILL.md) — future press release, not results
- [Document Kit](../document-kit/SKILL.md) — figure chrome only

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### imrad-skeleton.md

# RESEARCH PAPER  |  venue: [Nature / Science / Cell / NeurIPS / ICML / ARR / other]  |  [YYYY-MM-DD]
Corresponding: [name]     LLM use: [none / disclosed in Methods]     Overlapping MSS: [none / listed]
Epistemic clock: [confirmatory / registered / Registered Report Stage 1 or 2 / exploratory / mixed — labelled]

## Title

[distilled, indexable. Nature: ≤ 75 characters / two print lines; avoid numbers, acronyms, punctuation unless essential. ICMJE: study design in the title when the reporting guideline wants it.]

## Abstract (write last; miniature of the paper; every number appears in the body)

**ICMJE structured (default biomedical):** context; purpose; procedures (participants, settings, measurements, analysis); main findings **with effect sizes and statistical/clinical significance**; principal conclusions; **important limitations**. No over-interpretation. Trials: registration number at end.

**Nature summary paragraph (~200 words, fully referenced, outsiders):** (i) 2–3 sentences basic introduction; (ii) background + rationale; (iii) main conclusions introduced by “Here we show”; (iv) 2–3 sentences general context.

Refuse: “novel / new / for the first time / unprecedented / extremely / outstanding / amazingly.”

## Introduction

Context. Specific objective or hypothesis. Cite only pertinent work. **No results or conclusions of this study** (ICMJE).

## Methods (protocol-time information only)

How and why the study was done that way. A stranger with the data could reproduce. **Everything obtained during the study belongs in Results.**

- Eligibility / exclusion; source population
- Primary and secondary outcomes (prespecified)
- Procedures and equipment sufficient to replicate
- Statistical methods; software + **version**; effect sizes + CIs, not *P* alone
- **Prespecified vs exploratory** (including subgroups) — labelled here **before** Results
- Ethics / IRB / Helsinki if human; consent
- Exact *n* plan
- Data and code availability path (or labelled restriction + another verification avenue)
- LLM use if any (Nature: document here; ICMJE: humans accountable; LLM **not** an author)
- Venue extras: Cell STAR headings + Key Resources Table; Nature reporting summary; CONSORT 2025 for trials; registration ID (WHO ICTRP / ClinicalTrials.gov) at or before first consent

Nature: Methods typically ≤ 3,000 words; may be longer; no figures/tables in Methods. If Methods exist, **legends MUST NOT contain methods**.

## Results (evidence, no interpretation)

Logical sequence. Exact *n* used to calculate statistics (individual values, not a range if *n* varied). Define error bars (SD vs SEM). Exact *P* where relevant; F / t / df for ANOVA / t-tests. NeurIPS: name the variability factor (split, init, run).

**Figures as claims** — one claim per display item.

| Figure | Title sentence (what the display is) | What is depicted (not the result, not methods) | n | Error bars | Test | Prespecified Y/N |
|---|---|---|---|---|---|---|
| 1 | [ ] | [ ] | [ ] | [SD/SEM] | [ ] | [ ] |

Legend length: Nature formatting < 300 words; initial submission < 250. Science (search-confirmed): no “data not shown” for significant conclusions.

If mixed confirmatory + exploratory: **separate Results subsection** for exploratory (Nature RR). Exploratory **MUST NOT** carry the conclusions alone.

## Discussion

What the findings mean. Relation to prior work. **Limitations** (honest; NeurIPS reviewers instructed not to penalize). Do not repeat Results. Do not smuggle new methods/results into Limitations (ACL).

NeurIPS checklist: **NA** = the paper has no limitation (almost never true). **No** = limitations exist but were not discussed — fail.

ACL ARR: Limitations section required after conclusion (desk reject if missing).

## References (Vancouver / ICMJE)

Numbered in order of first mention. Arabic numerals. MEDLINE abbreviations. One publication per number. **Every non-result number in the paper has a citation.** Open the DOI. No predatory journals. No AI-invented refs. “In preparation” stays in the text, not the list (Nature). Nature Articles: up to ~50 main-text refs; titles required; *et al.* after five authors. Science (search-confirmed): complete author lists, no *et al.*

## End-matter (venue)

- Author contributions (ICMJE four criteria; Nature required)
- Competing interests; funding of **this** work only
- Data availability; code availability
- Ethics
- NeurIPS Paper Checklist (after refs; desk reject if missing)
- ICML 2026 **mandatory impact statement** (not in page limit)
- ARR Responsible NLP Checklist (incorrect/incomplete = desk reject from Dec 2024)

## Integrity

- Dual submission / duplicate publication: [none / declared]
- Related overlapping MSS under consideration or in press: [copies attached]
- Preprint: [URL / none] (preprint ≠ dual pub if disclosed)
- Plagiarism / token reuse (ARR ≤ 10%): [checked]
- LLM listed as author: **NO**

## ASK

[submit to venue / register the trial or Stage 1 first / split exploratory from confirmatory]
Owner: [corresponding]  Date: [ ]
Holes: [ ]
