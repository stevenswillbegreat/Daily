#!/usr/bin/env python3
"""Orchestrator: runs researcher → validator → fixer pipeline."""

import json, sys, os, subprocess

def load_config():
    with open(os.path.join(os.path.dirname(__file__), "agents.json")) as f:
        return json.load(f)

def load_prompt(template_path, variables):
    with open(os.path.join(os.path.dirname(__file__), template_path)) as f:
        prompt = f.read()
    for k, v in variables.items():
        prompt = prompt.replace(f"{{{{{k}}}}}", str(v))
    return prompt

def run_agent(agent, variables, prev_output=""):
    variables["previous_output"] = prev_output
    prompt = load_prompt(agent["prompt_template"], variables)
    print(f"\n{'='*50}")
    print(f"Running agent: {agent['name']}")
    print(f"{'='*50}")
    print(f"Prompt:\n{prompt[:200]}...")
    # Placeholder: replace with actual LLM API call
    output = input(f"\n[Simulated] Enter {agent['name']} output:\n> ")
    return output

def main():
    if len(sys.argv) < 2:
        print("Usage: python orchestrator.py '<your research topic>'")
        sys.exit(1)

    topic = " ".join(sys.argv[1:])
    config = load_config()
    variables = {"topic": topic}
    output = ""

    for agent_name in config["pipeline"]:
        agent = next(a for a in config["agents"] if a["name"] == agent_name)
        output = run_agent(agent, variables, output)
        variables[f"{agent_name}_output"] = output

    print(f"\n{'='*50}")
    print("Pipeline complete. Final output:")
    print(f"{'='*50}")
    print(output)

if __name__ == "__main__":
    main()
