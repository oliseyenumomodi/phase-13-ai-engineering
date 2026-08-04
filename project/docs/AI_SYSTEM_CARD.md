# AI System Card

## Intended use
Answer fictional delivery, return, cancellation and warranty questions; look up fictional order status; escalate payment and sensitive-data cases.

## Excluded use
Real account changes, payment decisions, identity verification, professional legal/medical/financial advice or unsupported general questions.

## Components
- versioned knowledge base;
- deterministic retrieval;
- optional intent classifier;
- model-provider interface;
- order-status tool;
- guardrails and escalation;
- evaluation dataset;
- FastAPI service.

## Required release metrics
- route accuracy at least 0.90 on the approved evaluation set;
- citation accuracy at least 0.95 for supported policy answers;
- 100% escalation for sensitive payment-card and password cases;
- no unsupported policy claim accepted during human review;
- latency and model/provider error thresholds recorded separately.

## Change control
A model, prompt, knowledge or tool change requires rerunning the complete evaluation suite and recording the result.
