---
type: paper-note
slug: poisoning-web-scale
title: "Poisoning Web-Scale Training Datasets Is Practical"
authors: "Carlini et al."
venue: "arXiv preprint"
year: 2023
doi_or_url: "arXiv:2302.10149"
tags: [data-poisoning, training-data-poisoning, ai-safety]
relevance: [projects/odsb-semantic-backdoors]
---

# Poisoning Web-Scale Training Datasets Is Practical

## Citation
Nicholas Carlini, Matthew Jagielski, Christopher A. Choquette-Choo, Daniel Paleka,
Will Pearce, Hyrum Anderson, Andreas Terzis, Kurt Thomas, and Florian Tramèr (2023).
*Poisoning Web-Scale Training Datasets Is Practical.*
[arXiv:2302.10149](https://arxiv.org/abs/2302.10149).

## Problem
Backdoor/poisoning papers often assume the attacker can inject training data. Is that actually
realistic for the web-scraped datasets used to train modern models?

## Method
Studies two poisoning paths: taking over expired domains referenced by datasets, and
timing changes to pages that dataset builders scrape. The paper estimates what an
attacker could change under these collection processes; it does not report poisoning a
full production training run.

## Key result
The authors estimate that an attacker could have poisoned 0.01% of LAION-400M or
COYO-700M for about US$60. This is a feasibility estimate for those datasets, not
evidence that they poisoned a deployed model.

## My take
The paper that makes "the attacker controls some training data" credible rather than assumed.
Modality-agnostic and recent.

## Connection to my work
The "why this matters now" grounding for ODSB's threat model (poisoned data / adapters from
public hubs) and for the hardware-agent project's data-trust assumptions.
