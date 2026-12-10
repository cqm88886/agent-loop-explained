# What is an AI agent, actually? — the loop, in runnable code

Companion repo for the [@AgentExplained](https://x.com/AgentExplained)
thread **"What is an AI agent, actually?"**

One concept, one repo, one working example at a time.

## The idea (from the thread)

- A chatbot is a single call: one input, one output, done.
- An agent wraps that call in a **loop**: give it a goal, let it pick a
  tool, run the tool, look at the result, repeat until the goal is done.
- A workflow is different again: *you* choose the steps in advance.
  Agent = the model chooses the steps. Workflow = you choose the steps.

So when someone says "we built an agent," ask: *"Where's the loop,
and who decides the next step?"* If there's no loop, it's a chatbot
with good marketing.

## Run it

```bash
python3 agent.py
```

No API key, no dependencies, no cost — just Python 3 and the standard
library. Expected output:

```
goal: Find the capital of France and save it to output/capital.txt

step 1: search_capital({'country': 'France'}) -> Paris
step 2: save_note({'path': 'output/capital.txt', 'text': 'Paris\n'}) -> saved to output/capital.txt
step 3: done.
```

## How it maps to the thread

| Thread post | Code |
| --- | --- |
| 2/ A chatbot is a single call | `search_capital("France")` on its own |
| 3/ The agent loop | `run_agent()` in `agent.py` |
| 4/ `while not done: decide → run → append` | the `for` loop inside `run_agent()` |
| 5/ Agent vs workflow | the model (`decide()`) picks the steps — nothing is hardcoded in order |

## Make it a real agent

`decide()` is a tiny rule-based stand-in for an LLM call, so the
example runs anywhere. To use a real model, replace **only**
`decide()` with a call to your LLM that returns one tool call
(`{"tool": ..., "args": {...}}` or `{"tool": "done"}`). The loop, the
tools, and the history stay exactly the same.

## License

MIT — see [LICENSE](LICENSE).
