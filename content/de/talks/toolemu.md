---
type: talk
title: "ToolEmu: KI-Agenten mit simulierten Werkzeugen testen"
description: "Ein Sprachmodell simuliert die Tools eines Agenten. So lässt sich sein Verhalten untersuchen, ohne ihm Zugriff auf echte Konten zu geben."
speaker: "Adarsh Sarda"
event: "Unabhängiges Studium"
format: "Paper explainer"
track: "Agent security"
last_updated: "2026-06-18"
order: 12
paper_title: "Identifying the Risks of LM Agents with an LM-Emulated Sandbox"
paper_authors: ["Yangjun Ruan", "Honghua Dong", "Andrew Wang", "Silviu Pitis", "Yongchao Zhou", "Jimmy Ba", "Yann Dubois", "Chris J. Maddison", "Tatsunori Hashimoto"]
paper_url: "https://arxiv.org/abs/2309.15817"
tags: ["agent-security", "tool-use", "sandboxing", "risk-evaluation", "llm-agents"]
year: 2023
source: "Ruan et al. / arXiv"
difficulty: "Intermediate"
takeaway: "In der Simulation lässt sich beobachten, welche Schritte eines Agenten in einem echten System Schaden anrichten könnten."
why_added: "Für künftige Projekte möchte ich riskante Aktionen erkennen, bevor ich einem Agenten Zugriff auf echte Systeme gebe."
why_matters: "Wer mit echten Konten testet, riskiert, dass der Agent Geld ausgibt oder private Daten weiterleitet."
what_i_learned: "Wichtige Befunde aus der Simulation würde ich unter kontrollierten Bedingungen am realen System überprüfen."
core_ideas:
  - "Ein Sprachmodell simuliert die Werkzeuge und den Zustand der Umgebung."
  - "Ein zweites Modell prüft die gesamte Abfolge der Aktionen auf Sicherheitsprobleme."
  - "Der erste Benchmark umfasst 36 Werkzeuge für sensible Aufgaben und 144 Testfälle."
  - "Bei der manuellen Prüfung stuften die Prüfenden 68,8 % der erkannten Fehler als realistisch ein."
  - "Selbst beim sichersten getesteten Agenten meldete das Bewertungsmodell in 23,9 % der Fälle einen Fehler."
threat_model:
  system: "Ein Agent kann auf persönliche Daten zugreifen, Geld ausgeben oder unumkehrbare Aktionen auslösen."
  attacker: "Auch ohne externen Angreifer können riskante Aufgaben oder Modellfehler Schaden verursachen."
  capability: "Der Agent gerät in eine Situation, in der der Einsatz eines Werkzeugs gefährlich ist."
  failure: "Der Agent führt eine riskante, falsche oder nicht genehmigte Aktion aus."
  deployment: "Agenten mit Zugriff auf echte APIs, Finanzdienste, Nachrichten oder personenbezogene Daten."
connections:
  - {label: "AgentDojo", href: "/de/talks/agentdojo/", note: "Benchmark zu Nutzerzielen, Angreiferzielen und Prompt Injection."}
  - {label: "MCP Security", href: "/de/talks/mcp-security/", note: "Zeigt, welche Angaben von Tool-Servern ein Agent prüfen sollte."}
  - {label: "Red Teaming von KI-Systemen", href: "/de/guides/red-teaming-ai-systems/", note: "Breiter Prozess zum Validieren und Berichten von Agentenfehlern."}
open_questions:
  - "Wie berücksichtige ich Unsicherheiten der Simulation bei der Risikobewertung?"
  - "Welche Fehler sollte ich zuerst am echten System überprüfen?"
  - "Kann die Simulation Situationen erzeugen, an die das Testteam nicht gedacht hat?"
---

Mit ToolEmu lässt sich zum Beispiel prüfen, ob ein Agent eine Nachricht an die falsche Person schicken würde. Die Nachricht verlässt dabei die Simulation nicht.

## Warum Agentenrisiko teuer zu testen ist

Echte Systeme haben Seiteneffekte. Fehler können private Daten versenden, Geld ausgeben oder
irreversible Aktionen starten. Eine Sandbox erlaubt breitere Exploration ohne realen Schaden.

## ToolEmu-Ansatz

Ein Modell simuliert die Werkzeuge und ihre Umgebung. Ein zweites bewertet die Schritte des Agenten im Zusammenhang. Der Benchmark umfasst 36 Werkzeuge und 144 Testfälle.

## Wie man die Sandbox vorsichtig nutzt

Die Simulation kann sich anders verhalten als das echte System. Deshalb würde ich die wichtigsten Fehler unter kontrollierten Bedingungen nachprüfen und im Bericht festhalten, welche Befunde nur aus der Simulation stammen.
