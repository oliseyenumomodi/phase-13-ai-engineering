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

## Run the completed project

You need Git and **Python 3.14 or newer** (verified on Python 3.14.11).
Use the `main` branch to run the reference implementation. The `starter` branch is for building it yourself.

```bash
git clone --branch main https://github.com/oliseyenumomodi/phase-13-ai-engineering.git
cd phase-13-ai-engineering/project
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
ASSISTANT_PROVIDER=mock python -m uvicorn support_assistant.api:app --host 127.0.0.1 --port 8000
```

On Windows PowerShell, use `py -3.14 -m venv .venv`, activate with `.\.venv\Scripts\Activate.ps1`, and set `$env:ASSISTANT_PROVIDER = "mock"` before running the same Uvicorn command. Keep the terminal running.

Open [interactive API docs](http://127.0.0.1:8000/docs), expand **POST /chat**, select **Try it out**, and submit:

```json
{"message": "Can I return an unused item after 10 days?"}
```

Expect `route: answer`, the 14-day returns policy, and `KB-RET-001` as the first citation. Try the other routes:

| Message | Expected |
| --- | --- |
| How long does standard delivery take? | `answer`: 3–5 business days, `KB-DEL-001` |
| Where is fictional order ORD-1001? | `tool`: dispatched (the date is fixed demo data) |
| My card was charged twice. | `escalate`: a person should handle it; no ticket is actually sent |
| Can I change the card on my order? | `escalate`: a payment change must go to a person |
| What is the weather in Kano? | `unsupported`: outside the approved FAQ |

[Health check](http://127.0.0.1:8000/health) should report `MockProvider`. Stop with Ctrl+C. No key, live customer data, or internet API requests are needed after installation.

## Run the tests

From `project/`, in the same environment:

```bash
python -m unittest discover -s tests -v
```

The evaluation checks the **first** citation. The mock answers using its first match, so the right citation buried later does not make a wrong policy answer correct. This is a small training dataset, not evidence of production readiness.

## OpenAI provider
Set `OPENAI_API_KEY`, set `OPENAI_MODEL` to an evaluated approved model, set `ASSISTANT_PROVIDER=openai`, then rerun the evaluation suite before use.

All customers, orders, policies and support conversations are fictional.
