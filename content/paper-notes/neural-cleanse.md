---
type: paper-note
slug: neural-cleanse
title: "Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks"
authors: "Wang et al."
venue: "IEEE S&P"
year: 2019
doi_or_url: "https://doi.org/10.1109/SP.2019.00031"
tags: [backdoor-attacks, model-evaluation, computer-vision]
relevance: [projects/odsb-semantic-backdoors]
---

# Neural Cleanse

## Citation
Bolun Wang, Yuanshun Yao, Shawn Shan, Huiying Li, Bimal Viswanath, Haitao Zheng, and
Ben Y. Zhao (2019). *Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural
Networks.* IEEE Symposium on Security and Privacy.
[Author copy](https://people.cs.uchicago.edu/~ravenben/publications/pdf/backdoor-sp19.pdf).

## Problem
Given a trained model you did not train, how do you tell whether it contains a backdoor and
remove it without knowing the trigger in advance?

## Method
For each output class, reverse-engineer the minimal input perturbation that forces that class.
A class needing an anomalously small perturbation is a candidate backdoor target; an outlier
detector over these perturbation sizes flags infected models and recovers the trigger. The
recovered trigger then drives mitigation (e.g. pruning / unlearning).

## Key result
In one GTSRB example in the paper's mitigation table, unlearning reduced attack success
from 97.40% to 0.14%, while clean classification accuracy changed from 96.51% to 92.91%.
These figures describe that setup, not every dataset or mitigation method.

## My take
The canonical detection baseline. Trigger-reconstruction is elegant but assumes a static,
input-space trigger: a useful boundary to probe.

## Connection to my work
A defensive counterpart to ODSB. Worth testing whether an input-perturbation detector
can be adapted to a trigger defined by the *order of turns*. The vision result alone
does not establish whether it would detect, or miss, ODSB.
