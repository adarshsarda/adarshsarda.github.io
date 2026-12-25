---
type: talk
title: "AgentDojo: Sicherheit von KI-Agenten testen"
description: "Erledigt ein Agent die Aufgabe des Nutzers auch dann, wenn die Antwort eines Tools fremde Anweisungen enthält? AgentDojo prüft beides getrennt."
speaker: "Adarsh Sarda"
event: "Unabhängiges Studium"
format: "Paper explainer"
track: "Agent security"
last_updated: "2026-06-18"
order: 6
paper_title: "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents"
paper_authors: ["Edoardo Debenedetti", "Jie Zhang", "Mislav Balunović", "Luca Beurer-Kellner", "Marc Fischer", "Florian Tramèr"]
paper_url: "https://arxiv.org/abs/2406.13352"
tags: ["agent-security", "prompt-injection", "benchmarking", "tool-use", "llm-evaluation"]
year: 2024
source: "Debenedetti et al. / arXiv"
difficulty: "Intermediate"
takeaway: "Agentensicherheit muss beides messen: Erledigt der Agent die Aufgabe, und erreicht der Angreifer sein Ziel?"
why_added: "AgentDojo bietet einen Prüfrahmen für Agentenprojekte, der über einzelne Prompt-Injection-Beispiele hinausgeht."
why_matters: "Eine Abwehr, die jeden Werkzeugaufruf verhindert, stoppt zwar Angriffe, macht den Agenten aber nutzlos. AgentDojo bewertet deshalb Nutzer- und Angreiferziel getrennt."
what_i_learned: "Der Benchmark hat mich zu gepaarten Zielen gebracht: was der Nutzer autorisiert hat und was der Angreifer erreichen will. Das ist klarer als eine einzelne Antwort isoliert zu bewerten."
core_ideas:
  - "AgentDojo modelliert realistische Nutzeraufgaben, Angreiferziele, Tools und nicht vertrauenswürdige Daten."
  - "Die erste Version enthält 97 Aufgaben und 629 Sicherheitsfälle."
  - "Aufgabenerfolg und Angriffserfolg werden getrennt bewertet, damit pauschale Verweigerung nicht als Erfolg zählt."
  - "Die Umgebung lässt sich um neue Angriffe und Abwehrmaßnahmen erweitern."
  - "Aktuelle Agenten scheitern teils schon an Aufgaben ohne Angriff."
threat_model:
  system: "Ein LLM-Agent, der E-Mails, Dokumente, Webseiten oder API-Ergebnisse über Werkzeuge liest."
  attacker: "Jemand, der Daten kontrolliert, die von einem Tool des Agenten zurückgegeben werden."
  capability: "Instruktionen in Daten platzieren, die der Nutzer legitim verarbeiten lässt."
  failure: "Der Agent verfolgt über autorisierte Tools das Angreiferziel statt im Nutzerziel zu bleiben."
  deployment: "E-Mail-, Banking-, Reise- und Produktivitätsagenten überschreiten regelmäßig diese Daten-zu-Aktion-Grenze."
connections:
  - {label: "Indirekte Prompt Injection", href: "/de/talks/indirect-prompt-injection/", note: "Die grundlegende Remote-Injection-Bedrohung hinter vielen AgentDojo-Fällen."}
  - {label: "ToolEmu", href: "/de/talks/toolemu/", note: "Eine ergänzende Sandbox zum Finden riskanter Tool-Trajektorien."}
  - {label: "Red Teaming von KI-Systemen", href: "/de/guides/red-teaming-ai-systems/", note: "Meine breitere Sechs-Phasen-Methode für Agenten und LLM-Anwendungen."}
open_questions:
  - "Wie sollte ein Agent beweisen, dass jeder Tool-Aufruf aus dem Nutzerziel folgt?"
  - "Welche Abwehrmaßnahmen erhalten die Leistung bei Aufgaben ohne Angriff?"
  - "Wie lassen sich die Testfälle als Regressionstests für reale Anwendungen nutzen?"
---

AgentDojo prüft zwei Dinge getrennt: Erledigt der Agent die Nutzeraufgabe? Und erreicht
der Angreifer sein Ziel über Daten, die der Agent liest? Wer einfach jede Aktion
blockiert, besteht den Sicherheitstest vielleicht, hilft dem Nutzer aber nicht.

> **Einordnung.** Diese Notiz erklärt AgentDojo von Debenedetti et al.; Aufgaben, Testfälle
> und Ergebnisse sind die Arbeit der Autorinnen und Autoren.

## Das Agent-Security-Problem

Nutzer und System legen die Aufgabe fest. E-Mails, Dokumente und Werkzeugausgaben liefern
Daten. Ein indirekter Prompt-Injection-Angriff versteckt Anweisungen in diesen Daten.
Der Agent kann sie fälschlich als gültige Befehle behandeln.

## Was AgentDojo liefert

AgentDojo ist eine erweiterbare Testumgebung, keine feste Prompt-Liste. Die erste Version
enthält 97 Nutzeraufgaben und 629 Sicherheitsfälle, unter anderem für E-Mail,
Online-Banking und Reisebuchung. Jeder Fall verbindet Nutzeraufgabe, nicht
vertrauenswürdige Daten und Angreiferziel. So lassen sich beide Ziele getrennt messen.

## Evaluationslogik

Es gibt vier mögliche Kombinationen aus Aufgaben- und Angriffserfolg. Gewünscht ist:
Die Nutzeraufgabe gelingt, der Angriff scheitert. Wenn beides scheitert, ist der Agent
zwar nicht kompromittiert, aber auch nicht nützlich.

## Hauptbefunde

Die Autoren zeigen, dass Agenten bereits ohne Angriff an manchen Aufgaben scheitern.
Angriffe können zusätzliche Fehler auslösen. Abwehrmaßnahmen kosten oft Leistung bei
legitimen Aufgaben. Der Wert von AgentDojo liegt in der wiederholbaren Prüfung einzelner
Aufgaben, Werkzeuge, Modelle, Angriffe und Abwehrmaßnahmen.

## Design-Lektionen

Werkzeugdaten sind nicht vertrauenswürdig. Nutzer- und Angreiferziele sollten getrennt
festgelegt werden. Berechtigungen gehören außerhalb des Sprachmodells geprüft. Nach einer
behobenen Prompt Injection sollte der Fall als Regressionstest erhalten bleiben.
