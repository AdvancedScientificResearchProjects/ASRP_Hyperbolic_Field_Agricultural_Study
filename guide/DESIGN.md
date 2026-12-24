**English | [Русский](DESIGN.ru.md)**

[← Hyperbolic Field Agricultural Study](../README.md) · [Guide index](README.md)

<div align="center">

# The plan: protocol v8.3

</div>

## The plan in one picture

<div align="center">
<a href="assets/diagrams/design-matrix.en.svg"><picture><source media="(max-width: 600px)" srcset="assets/diagrams/design-matrix-mobile.en.svg"><img src="assets/diagrams/design-matrix.en.svg" width="100%" alt="Grid of the 13 planned groups: control and channels 17, 19, 21 in four modes each, every cell reading zero photos; on the right the design factors, 6 crops, 8 substrates, 200 seeds per group and crop, 15,600 seeds, and channel 14 as a separate hypothesis"></picture></a>

<details><summary>Figure description</summary>

A table of the 13 planned groups of protocol v8.3: one control group, and channels 17, 19 and 21 each in four modes, direct, water, crystal and combined. Every cell reads zero photos, 13 of 13 bins are empty placeholders. On the right the design factors: 6 crops, 8 substrates, 200 seeds per group and crop, 15,600 seeds in total, a design number and not an executed trial. Channel 14, mutagenesis, is a separate hypothesis without a group.

</details>
</div>

The planned trial has <!--n:rct_bins-->13<!--/n--> groups: one control and channels 17, 19 and 21, each in four modes (**direct** exposure, **water**, **crystal**, **combined**).<!-- /claim:f-readme-plan-evidence-groups-13 --> With <!--n:crops-->6<!--/n--> crops, <!--n:substrates-->8<!--/n--> substrates and <!--n:seeds_per_group-->200<!--/n--> seeds per group and crop the design counts **<!--n:seeds_total-->15,600<!--/n-->** seeds. <!-- claim:f-ecosystem-open-photos-percipient-protocol-v83-text-missing -->The protocol text of v8.3 itself is **not in this repository**; the plan is known from the previous README and the data layout.<!-- /claim:f-ecosystem-open-photos-percipient-protocol-v83-text-missing --> Everything below is a plan; the folders `data/<channel>-<mode>/` exist as <!--n:rct_bins_empty-->13<!--/n--> empty placeholders.

## Treatment groups

<picture><source media="(max-width: 600px)" srcset="assets/diagrams/treatment-groups-mobile.en.svg"><img src="assets/diagrams/treatment-groups.en.svg" alt="Treatment groups: control C0 and channels 17, 19, 21 with four modes each, all leading to Measurements"></picture>

<details><summary>Figure description</summary>

Redrawn schema. Control C0 and three channels, 17, 19 and 21, each with four modes: direct, water, crystal, combined. Control and all three channels lead to one box, Measurements. 13 groups planned, 13 without data.

</details>

Original figure: [`charts/mermaid/root_1.png`](../charts/mermaid/root_1.png)

> **Channel 14 (Mutagenic):** Separate investigation of mutagenic effects on seed germination, which must be included in the hypotheses.

## Channel 14: mutagenesis hypothesis

Hyperbolic radiation on channel 14 presumably induces mutagenesis in plants, analogous to classical gamma irradiation<!-- /claim:f-readme-plan-evidence-channel14-mutagenesis-hypothesis -->, but through a hyperbolic field. The goal is to obtain new plant varieties with novel properties. In the classical approach, a large sample (thousands of seeds) is irradiated with gamma radiation, then mutations are analyzed. The plan uses hyperbolic radiation instead of gamma. Possible channel combinations: 14, 14+17, 14+19. <!-- claim:f-readme-plan-evidence-channel14-no-data -->**No data on this hypothesis exists in the repository.**<!-- /claim:f-readme-plan-evidence-channel14-no-data -->

## Soil substrate matrix

| Code | Substrate | Purpose |
|---|---|---|
| **S0** | Germination base | Baseline |
| **S1** | Nutrient gauze | Hydroponic |
| **S2** | Poor soil | Stress test |
| **S3** | Medium soil | Standard |
| **S4** | Rich soil | Optimal |
| **S5** | Stony soil | Stress test |
| **S6** | Mars regolith simulant (JSC Mars-1) | Space agriculture |
| **S7** | Moon regolith simulant (LMS-1) | Space agriculture |

## Water treatment protocol

| Parameter | Value |
|---|---|
| **Water type** | Distilled |
| **Volume** | 5L per treatment |
| **Container** | Glass beaker |
| **Distance from emitter** | 10 cm |
| **Exposure time** | <!-- claim:s-agricultural-water-treatment-protocol -->60 min<!-- /claim:s-agricultural-water-treatment-protocol --> |
| **Channels** | 17, 19, 21 |
| **Temperature** | 20–22°C |
| **Usage window** | Within 24h |

The emitter hardware itself is not described anywhere in the repository.<!-- /claim:f-readme-plan-evidence-emitter-not-described -->

## Planned timeline

<picture><source media="(max-width: 600px)" srcset="assets/diagrams/planned-schedule-mobile.en.svg"><img src="assets/diagrams/planned-schedule.en.svg" alt="Planned schedule: five quarters from March 2026 to March 2027"></picture>

<details><summary>Figure description</summary>

Redrawn schema, five quarters left to right: 2026 Q1: Mar: Protocol Finalization v8.3; 2026 Q2: Apr: Equipment Setup, May: Pilot Experiment, Jun: Main Experiment Start; 2026 Q3: Jul-Aug: Main Experiment, Sep: Growth Monitoring; 2026 Q4: Oct-Nov: Growth Monitoring, Dec: Data Analysis Start; 2027 Q1: Jan: Data Analysis, Feb-Mar: Publication. All of it is a plan.

</details>

Original figure: [`charts/mermaid/root_2.png`](../charts/mermaid/root_2.png)

The schedule is about 7 months in 7 phases: protocol finalisation in March 2026, equipment set-up in April, a pilot in May, the main experiment from June, growth monitoring, <!-- claim:s-agricultural-schedule-publication-2027 -->data analysis from December, publication in February-March 2027<!-- /claim:s-agricultural-schedule-publication-2027 -->. <!-- claim:f-readme-plan-evidence-plan-schedule-open-issues -->Issues #4 to #8 for these phases are still open on the previous README's list, with due dates in Q2-Q3 2026<!-- /claim:f-readme-plan-evidence-plan-schedule-open-issues --> ([ecosystem page](ECOSYSTEM.md#active-issues-and-tasks)). The dated pilot work that did happen is on the [timeline](PILOT.md#what-exists-today).
