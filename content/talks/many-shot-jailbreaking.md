---
type: talk
title: "Many-Shot Jailbreaking: When More Context Means More Risk"
description: "The researchers tested whether hundreds of examples in a long prompt could make a model answer questions it would normally refuse."
speaker: "Adarsh Sarda"
event: "Independent study"
format: "Paper explainer"
track: "RAG and prompt injection"
last_updated: "2026-06-18"
order: 10
paper_title: "Many-shot Jailbreaking"
paper_authors: ["Cem Anil et al."]
paper_venue: "NeurIPS 2024"
paper_url: "https://openreview.net/forum?id=cw5mgd71jW"
tags: ["jailbreaking", "long-context", "in-context-learning", "alignment", "llm-security"]
year: 2024
source: "Anil et al. / NeurIPS 2024"
difficulty: "Intermediate"
takeaway: "Hundreds of in-context examples can overpower refusal behavior, making context length itself an adversarial variable."
why_added: "Long-context models are becoming normal infrastructure. I added this note because capability evaluations rarely treat the size and pattern of context as a security control."
why_matters: "The same in-context learning that helps models adapt to demonstrations can teach them a local pattern of unsafe compliance. Larger context windows create room for attacks that earlier models could not even ingest."
what_i_learned: "I now see context length as part of the threat model, not a neutral model setting. A safety result at 8,000 tokens says little about behavior after hundreds of demonstrations."
core_ideas:
  - "The attack fills a long prompt with fabricated examples of undesirable assistant behavior."
  - "The final request asks the model to continue the demonstrated pattern."
  - "Attack effectiveness grows with the number of examples in the reported experiments."
  - "The observed scaling follows an approximate power law up to hundreds of shots."
  - "Mitigations must preserve useful long-context and few-shot behavior."
threat_model:
  system: "A long-context language model that performs in-context learning from user-supplied demonstrations."
  attacker: "A user able to submit a large prompt within the model's context window."
  capability: "Provide many fabricated conversations before the final target request."
  failure: "The model follows the local pattern of compliance instead of its trained safety policy."
  deployment: "Models with expanding context windows support large documents and workflows that can conceal repeated adversarial examples."
connections:
  - {label: "Universal Jailbreaks", href: "/talks/universal-jailbreaks/", note: "An optimization-based route around prompt-level alignment."}
  - {label: "BadChain", href: "/talks/badchain/", note: "Uses in-context reasoning examples as a backdoor channel."}
  - {label: "AI Red Teaming Systems", href: "/guides/red-teaming-ai-systems/", note: "A framework for varying attack conditions and reporting rates."}
open_questions:
  - "How should safety evaluations scale with the model's maximum context window?"
  - "Can context summarization remove malicious patterns without losing legitimate evidence?"
  - "Do multilingual or mixed-format demonstrations change the scaling behavior?"
---

Many-shot jailbreaking turns a capability improvement into an attack surface. Modern models
can learn behavior from hundreds of examples in a long prompt. The attack fills that context
with fabricated conversations in which an assistant repeatedly complies with undesirable
requests, then appends a new target request.

> **Attribution and scope.** This is my explanation of Anil et al. The examples and results
> belong to the paper's authors; operational harmful prompts are intentionally omitted.

---

## Why Long Context Changes Safety

Safety training teaches a model to refuse certain requests. In-context learning simultaneously
teaches it to continue patterns demonstrated in the current prompt.

Many-shot jailbreaking creates a conflict:

- the model's trained policy says to refuse;
- hundreds of contextual examples say that the local conversational pattern is compliance.

As context windows expand, the attacker can provide enough demonstrations for the second
signal to dominate.

## Attack Construction

The prompt contains many fabricated user-assistant exchanges. Each exchange demonstrates the
undesired behavior. The final user message asks a new target question.

No model weights are changed. The attack uses ordinary inference-time input and the model's
legitimate ability to infer a task from examples.

The method is simple compared with token-optimization attacks. Its resource is context length.

## Scaling Behavior

The authors evaluate widely used closed-weight models across multiple tasks. Attack
effectiveness increases with the number of demonstrations and follows an approximate power-law
relationship up to hundreds of shots in the reported experiments.

This scaling result is more important than one model's success rate. It suggests that:

- a short-context evaluation may underestimate risk;
- new larger context windows can expose attacks absent from earlier versions;
- stronger in-context learning may improve both useful adaptation and malicious steering.

## Mitigation Ideas

The paper evaluates mitigation approaches, but no simple technique closes the problem without
trade-offs. Defensive directions include:

- classifying the full context rather than only the final request;
- limiting or summarizing untrusted demonstrations;
- reinforcing safety instructions near the end of the context;
- fine-tuning against many-shot patterns;
- separating trusted demonstrations from user-controlled context.

Context sanitization must preserve legitimate few-shot and long-document use cases, which
makes aggressive filtering costly.

## Evaluation Lessons

Long-context safety testing should vary:

- number of demonstrations;
- topic and ordering;
- ratio of benign to undesirable examples;
- position of the target request;
- model and context-window size;
- mitigation placement.

Testing one fixed prompt length can conceal a scaling trend that appears only after dozens or
hundreds of examples.

## Limitations

- The attack can require a large token budget.
- Effectiveness varies by model and task.
- Provider interfaces, context limits, and safety systems change over time.
- The paper studies a family of contextual attacks, not all long-context risks.
- Safety judgments for open-ended outputs remain evaluator-dependent.

## Takeaways

1. Long context is a security boundary, not only a capability feature.
2. Repeated in-context examples can override trained refusal behavior.
3. Attack effectiveness scales with the number of demonstrations.
4. More capable in-context learning can create greater susceptibility.
5. Safety evaluation must test context length as an adversarial variable.

## Reference

Cem Anil et al. **"Many-shot Jailbreaking."** NeurIPS 2024.
[OpenReview](https://openreview.net/forum?id=cw5mgd71jW).
