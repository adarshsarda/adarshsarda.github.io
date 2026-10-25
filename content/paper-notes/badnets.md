---
type: paper-note
slug: badnets
title: "BadNets: Identifying Vulnerabilities in the ML Supply Chain"
authors: "Gu, Dolan-Gavitt, Garg"
venue: "arXiv preprint"
year: 2017
doi_or_url: "arXiv:1708.06733"
tags: [backdoor-attacks, data-poisoning, computer-vision]
relevance: [projects/odsb-semantic-backdoors]
---

# BadNets

## Citation
Tianyu Gu, Brendan Dolan-Gavitt, and Siddharth Garg (2017). *BadNets: Identifying
Vulnerabilities in the Machine Learning Model Supply Chain.*
[arXiv:1708.06733](https://arxiv.org/abs/1708.06733).

## Problem
What happens when model training is outsourced or a pretrained model is downloaded from an
untrusted source? Can an attacker hide malicious behaviour in the weights?

## Method
Training-data poisoning installs a backdoor: inputs carrying a small trigger pattern are
relabeled to a target class. The model learns to behave normally on clean inputs but
misclassify any triggered input. Demonstrated on digit and traffic-sign recognition.

## Key result
The authors report that a backdoor survived transfer to a Swedish traffic-sign task. In
that setting, triggered inputs reduced classification accuracy by 25% on average. This is
a result for their vision setup, not a general backdoor success rate.

## My take
The foundational backdoor paper and the origin of the supply-chain framing. Trigger is a
fixed visual pattern: surface-level and content-based.

## Connection to my work
The shared ancestor of ODSB (text) and the planned vision project. ODSB's contribution is to
move the trigger off the content axis entirely: from a pixel pattern to an *ordering of
abstract intents* that content filters cannot see.
