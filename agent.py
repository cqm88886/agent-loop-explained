"""What is an AI agent, actually? The loop, in runnable code.

Companion repo for the @AgentExplained thread
"What is an AI agent, actually?" — https://x.com/AgentExplained

The whole trick is the loop (thread post 4/7):

    while not done:
        action = llm.decide(goal, history)
        result = run(action)
        history.append(result)

Everything else — memory, planning, multi-agent — is decoration
on this loop.

`decide()` below is a tiny rule-based STAND-IN for an LLM call, so
this runs with zero API keys and zero cost. To use a real model,
replace only `decide()` with a call to your LLM that returns one
of the tool calls; the loop, the tools, and the history stay the same.

Run:  python3 agent.py
"""

import json
import os

# --- Tools: the only ways the agent can affect the world -----------

KNOWLEDGE = {"France": "Paris", "Japan": "Tokyo", "Brazil": "Brasilia"}


def search_capital(country):
    """Tool 1: look up a capital in a tiny knowledge base."""
    return KNOWLEDGE.get(country, "unknown")


def save_note(path, text):
    """Tool 2: write text to a file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return f"saved to {path}"


TOOLS = {"search_capital": search_capital, "save_note": save_note}


# --- The "LLM": a stand-in. Swap this one function for a real call. --
def decide(goal, history):
    """Pick the next tool call given the goal and what happened so far.

    A real LLM would read `goal` + `history` and return a tool call.
    This stand-in follows the same contract and returns the same shape:
    {"tool": ..., "args": {...}} or {"tool": "done"}.
    """
    if not history:
        return {"tool": "search_capital", "args": {"country": "France"}}
    if history[-1]["tool"] == "search_capital":
        capital = history[-1]["result"]
        return {
            "tool": "save_note",
            "args": {"path": "output/capital.txt", "text": capital + "\n"},
        }
    return {"tool": "done"}


# --- The agent loop: this is the whole trick -------------------------
def run_agent(goal, max_steps=5):
    history = []
    for step in range(1, max_steps + 1):
        action = decide(goal, history)  # the model chooses the step
        if action["tool"] == "done":
            print(f"step {step}: done.")
            return history
        result = TOOLS[action["tool"]](**action["args"])  # run the tool
        print(f"step {step}: {action['tool']}({action['args']}) -> {result}")
        history.append({"tool": action["tool"], "result": result})
    print("stopped: max steps reached, goal not finished.")
    return history


if __name__ == "__main__":
    goal = "Find the capital of France and save it to output/capital.txt"
    print(f"goal: {goal}\n")
    history = run_agent(goal)
    print("\nhistory:")
    print(json.dumps(history, indent=2))
    print("\nDone — check output/capital.txt")
