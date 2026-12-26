
# Week 02 - Multi-Model AI Chat Backend

## 1. Objective

Build a command-line chat backend that supports a deterministic
mock provider and optional OpenAI and Gemini API integrations.

The application validates inputs, normalizes responses, manages
bounded conversation histories, simulates asynchronous streaming,
and safely dispatches registered tools.

## 2. Project files

- `provider.py` - provider adapter and input validation
- `chat.py` - interactive CLI and conversation history
- `w2stream.py` - asynchronous stream simulation
- `tools_demo.py` - allowlisted function-call dispatcher
- `test_week02.py` - automated regression tests
- `requirements.txt` - optional provider SDK dependencies
- `evaluation.csv` - test evidence and actual results
- `README.md` - documentation and execution instructions

## 3. Requirements

- Python 3.11 or later recommended
- VS Code or another Python editor
- OpenAI and Gemini SDKs only for optional real API calls
- An approved API key and supported model identifier for the
  provider you choose to test

## 4. Setup on Windows PowerShell

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Run the mock provider:

```powershell
python provider.py
```

Start the interactive chat:

```powershell
python chat.py
```

Select `mock` and type messages. Type `exit` to quit.

Run the streaming demonstration:

```powershell
python w2stream.py
```

Run the tool dispatcher demonstration:

```powershell
python tools_demo.py
```

Run automated regression tests:

```powershell
python -m unittest -v test_week02
```

Install optional SDKs only when needed:

```powershell
python -m pip install -r requirements.txt
```

## 5. Architecture

```text
User
 |
 v
CLI application (chat.py)
 |
 v
Provider adapter (provider.py)
 |                  |
 v                  v
Mock provider     External LLM APIs
                  OpenAI / Gemini
 |
 v
Normalized result: mode + text
 |
 v
CLI response

Separate modules:
- Conversation history
- Async mock streaming
- Registered tool dispatcher
- Automated regression tests
```

## 6. API key security

The application reads API keys from environment variables.
Keys must not be hardcoded in source code, committed to Git,
or included in screenshots and test reports.

The client application holds the key for its own outgoing API
request in this local demonstration. In a deployed web application,
the trusted backend server should hold the provider key rather
than exposing it to browser clients.

## 7. Error handling

- Blank or oversized prompts are rejected.
- Unknown providers and unknown tools are rejected.
- Missing credentials produce a readable configuration error.
- Empty responses and simulated provider failures are handled.
- A simulated interrupted stream preserves partial text.
- HTTP 401 requires authentication correction.
- HTTP 429 requires quota/rate-limit inspection.
- HTTP 503 indicates a potentially temporary service failure.

Retries must be limited and appropriate to the error.

## 8. Usage estimate

Illustrative prices only; these are not current provider quotes.

Estimated cost = input tokens / 1,000,000 * example input price
               + output tokens / 1,000,000 * example output price

For example, assume:
- Input: 1,000 tokens
- Output: 500 tokens
- Hypothetical input price: $1 per million tokens
- Hypothetical output price: $2 per million tokens

Estimated cost = $0.001 + $0.001 = $0.002

Actual pricing depends on the selected model and current
provider pricing. Mock mode makes no paid API request.

## 9. Known limitations

- Mock mode returns fixed text and does not perform AI inference.
- Streaming is simulated; it does not stream from a real API.
- Conversation history is stored in memory and is not sent back
  to the provider as context.
- The tool dispatcher uses predefined local examples rather
  than real model-generated function calls.
- Actual API availability and costs depend on provider settings.

## 10. Test evidence

Run `python -m unittest -v test_week02` and record the actual
outcome of each test in `evaluation.csv`.

Do not report a test as passed unless it was executed and passed.
