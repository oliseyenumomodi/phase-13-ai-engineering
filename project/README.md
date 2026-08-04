# AI-Powered Customer Support Assistant

A fictional AI Engineering capstone.

## Features
- versioned FAQ knowledge base;
- deterministic local retrieval;
- grounded answers with source IDs;
- sensitive-data and payment escalation;
- fictional order-status tool;
- provider interface;
- deterministic mock provider;
- optional OpenAI Responses API provider;
- optional scikit-learn intent classifier;
- FastAPI service;
- evaluation JSONL and evaluator;
- AI system card and red-team cases.

## Tests
```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Local deterministic service
Install dependencies and run:
```bash
ASSISTANT_PROVIDER=mock uvicorn support_assistant.api:app --reload
```

## OpenAI provider
Set `OPENAI_API_KEY`, set `OPENAI_MODEL` to an evaluated approved model, set `ASSISTANT_PROVIDER=openai`, then rerun the evaluation suite before use.

All customers, orders, policies and support conversations are fictional.
