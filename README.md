# Agent Crew Sim — Multi-Agent Orchestration (Portfolio)

A tiny, **offline** multi-agent orchestration demo, inspired by (not copied from)
CrewAI (55.5k★) and Microsoft AutoGen (59.7k★). Instead of calling an LLM API,
it simulates a **role-playing agent crew** that runs a structured critique loop to
refine an answer to a task — demonstrating the *orchestration pattern* (roles,
handoff, critique, consensus) without network or keys.

This is an ORIGINAL reimplementation of the *idea*. Theme variant: **Red-Team vs
Blue-Team** — a "Builder" agent proposes a solution, a "Red Team" agent attacks it,
and a "Blue Team" agent hardens it. Maps to your Google Cybersecurity cert.

## Why this gets you hired
Agent orchestration is the hottest 2025–26 skill (AutoGen/CrewAI/LangGraph all 30k–60k★).
Showing you understand *roles + handoff + critique loops* — even offline — signals you
get the architecture, not just how to call a chatbot.

## Install
```bash
pip install -r requirements.txt
```

## Usage
```bash
python crew.py --task "Design a secure login flow"
```
Prints the Builder proposal, Red-Team critique, Blue-Team hardened version, and a
consensus score. Deterministic (no randomness) so it's reproducible in a portfolio.

## How it works (KISS)
- 3 agent roles, each a pure function with a system "persona" + a transform on the text.
- Loop: Builder → RedTeam (attack) → BlueTeam (harden) → score (overlap-based quality).
- Fully offline, no API keys. Swap the functions for real LLM calls later.

## Research that informed it
| Repo | Stars | What I took |
|-------|-------|--------------|
| microsoft/autogen | 59.7k | agent conversation/handoff pattern |
| crewAIInc/crewAI | 55.5k | role-playing crew + task delegation |
| langchain-ai/langgraph | 37.3k | stateful graph of steps |

Code is original — inspired by the ideas, reimplemented.

## Status
Portfolio proof of agent-orchestration fundamentals. Next: wire a real LLM per role.
