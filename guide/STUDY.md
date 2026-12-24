**English | [Русский](STUDY.ru.md)**

[← Hyperbolic Field Agricultural Study](../README.md) · [Guide index](README.md)

<div align="center">

# The study: what it is and what it asks

</div>

## What the study is

This repository holds the **design of a planned randomized controlled trial (RCT)** of hyperbolic-field exposure on seed germination, plant growth dynamics and agricultural yield, **plus a small pilot layer** of photographs and image analyses.<!-- /claim:s-agricultural-repo-holds-rct-design --> <!-- claim:s-agricultural-trial-would-compare-arms -->The trial would compare direct exposure, water-mediated effects and crystal-based treatment across <!--n:crops-->6<!--/n--> crop varieties and <!--n:substrates-->8<!--/n--> substrates, including Mars and Moon regolith simulants for space agriculture.<!-- /claim:s-agricultural-trial-would-compare-arms -->

**Read the data status before any result is inferred.** Protocol <!--n:protocol_version-->v8.3<!--/n--> is complete (as the previous README states; its text is not in this repository), but <!-- claim:s-agricultural-protocol-v83-complete-no-results -->**no quantitative RCT results exist yet**: all <!--n:rct_bins-->13<!--/n--> group bins in `data/` are empty placeholders<!-- /claim:s-agricultural-protocol-v83-complete-no-results --> (<!--n:rct_bins_empty-->13<!--/n--> of <!--n:rct_bins-->13<!--/n-->). <!-- claim:f-readme-plan-evidence-no-confirmatory-claim -->**No claim anywhere in the repository is confirmatory, statistically significant, dose-response, or based on completed trials.**<!-- /claim:f-readme-plan-evidence-no-confirmatory-claim --> <!-- claim:f-readme-plan-evidence-goals-are-targets -->Targets in the goals table below are protocol-defined hypotheses, not measured outcomes.<!-- /claim:f-readme-plan-evidence-goals-are-targets -->

The pilot layer is real but small: <!-- claim:s-agricultural-pilot-layer-composition --><!--n:photos-->23<!--/n--> tray photographs, one laid-down germination experiment (exp29) without a result, a one-frame blind-model comparison, two microscopy analyses, and a subjective percipient layer.<!-- /claim:s-agricultural-pilot-layer-composition --> See [Pilot data](PILOT.md) and [Evidence](EVIDENCE.md).

## Why it exists

The study is the agricultural sibling of the other hyperbolic-field studies of ASRP (blood plasma, yeast, DAAT crystal). <!-- claim:s-agricultural-effect-on-seeds-question -->It asks whether the emitter and channel technology behind patent application KZ 2025/1095.1 has any observable effect on seeds and plants<!-- /claim:s-agricultural-effect-on-seeds-question -->: faster germination, better growth, resilience in poor substrates and regolith, treated water, passive crystal effects. It is **exploratory** and **asserts no separate IP claim** of its own; the patent link is described on the [ecosystem page](ECOSYSTEM.md). The repository states no result that feeds a publication or a product.

## Key metrics

These are design numbers of the plan, not outcomes. <!-- claim:s-agricultural-seed-total-build-check -->The seed total is the product of the groups, seeds per group and crops (checked at build time).<!-- /claim:s-agricultural-seed-total-build-check -->

| Parameter | Value |
|---|---|
| **Study type** | <!-- claim:s-agricultural-study-type-rct-planned -->Randomized controlled trial (RCT), planned<!-- /claim:s-agricultural-study-type-rct-planned --> |
| **Protocol version** | <!-- claim:s-agricultural-protocol-version-date --><!--n:protocol_version-->v8.3<!--/n--> (March 2026)<!-- /claim:s-agricultural-protocol-version-date --> |
| **Duration** | <!-- claim:f-readme-plan-evidence-duration-196-226-days -->196–226 days (~7 months), planned<!-- /claim:f-readme-plan-evidence-duration-196-226-days --> |
| **Treatment groups** | <!-- claim:f-readme-plan-evidence-groups-13 --><!--n:rct_bins-->13<!--/n--> (1 control + 12 treatment)<!-- /claim:f-readme-plan-evidence-groups-13 --> |
| <!-- claim:s-agricultural-crops-6 -->**Crops**<!-- /claim:s-agricultural-crops-6 --> | <!--n:crops-->6<!--/n--> |
| **Seeds per group** | <!-- claim:f-readme-plan-evidence-seeds-200-per-group-crop --><!--n:seeds_per_group-->200<!--/n--><!-- /claim:f-readme-plan-evidence-seeds-200-per-group-crop --> |
| **Total seeds** | <!-- claim:f-readme-plan-evidence-seeds-total-15600 --><!--n:seeds_total-->15,600<!--/n--><!-- /claim:f-readme-plan-evidence-seeds-total-15600 --> |
| **Substrates** | <!-- claim:f-readme-plan-evidence-substrates-8 --><!--n:substrates-->8<!--/n--> (including Mars/Moon regolith simulants)<!-- /claim:f-readme-plan-evidence-substrates-8 --> |
| **Channels** | <!-- claim:s-agricultural-channels-17-19-21-14 -->17, 19, 21 (+ Channel 14 mutagenic)<!-- /claim:s-agricultural-channels-17-19-21-14 --> |
| **Patent** | KZ 2025/1095.1 (an application, not a granted patent) |

## Research goals

Seven measurable goals. The expected effects are **targets written into the plan**, not findings.

| Goal | Target | Expected effect (planned) |
|---|---|---|
| **G1** Germination acceleration | T50 (time to 50% germination) | <!-- claim:f-readme-plan-evidence-g1-t50 -->-20–40% reduction<!-- /claim:f-readme-plan-evidence-g1-t50 --> |
| **G2** Germination rate | Germination percentage | <!-- claim:f-readme-plan-evidence-g2-germination-rate -->+10–20% increase<!-- /claim:f-readme-plan-evidence-g2-germination-rate --> |
| **G3** Growth rate | Plant height, biomass | <!-- claim:f-readme-plan-evidence-g3-growth-rate -->+15–30% increase<!-- /claim:f-readme-plan-evidence-g3-growth-rate --> |
| **G4** Stress resilience | Survival in poor substrates | <!-- claim:f-readme-plan-evidence-g4-regolith-survival -->>80% in regolith<!-- /claim:f-readme-plan-evidence-g4-regolith-survival --> |
| **G5** Yield optimization | Seed yield per plant | <!-- claim:f-readme-plan-evidence-g5-yield -->+10–25% increase<!-- /claim:f-readme-plan-evidence-g5-yield --> |
| **G6** Water treatment | Treated water effects | <!-- claim:f-readme-plan-evidence-g6-water -->Measurable growth difference<!-- /claim:f-readme-plan-evidence-g6-water --> |
| **G7** Crystal treatment | Passive field effects | <!-- claim:f-readme-plan-evidence-g7-crystal -->Validate crystal efficacy<!-- /claim:f-readme-plan-evidence-g7-crystal --> |

## Measurements

| Category | Parameters |
|---|---|
| **Primary** | <!-- claim:f-readme-plan-evidence-measures-primary -->Germination time (T50), germination percentage, germination uniformity<!-- /claim:f-readme-plan-evidence-measures-primary --> |
| **Secondary** | Plant height, leaf count, stem diameter, chlorophyll (SPAD), fresh/dry biomass, seed yield |

None of these has been measured in the repository.<!-- /claim:f-readme-plan-evidence-measures-none-done --> The pilot reports use image-derived proxies instead (green fraction, nuclei area, embeddings), see [Pilot data](PILOT.md).
