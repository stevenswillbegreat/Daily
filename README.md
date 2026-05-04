# Agent Team: Research → Validate → Fix

A 3-agent pipeline where each agent builds on the previous agent's output.

## Agents

| Agent | Role |
|-------|------|
| **Researcher** | Searches the web for information on a topic |
| **Validator** | Reviews research for accuracy, flags issues |
| **Fixer** | Fixes all issues and produces final report |

## Structure

```
agents.json          # Pipeline config
orchestrator.py      # Runs the pipeline
prompts/
  researcher.md      # Researcher prompt template
  validator.md       # Validator prompt template
  fixer.md           # Fixer prompt template
```

## Usage

```bash
python orchestrator.py "your research topic"
```

## Customization

- Edit prompt templates in `prompts/` to change agent behavior
- Modify `agents.json` to reorder or add agents
- Replace the simulated input in `orchestrator.py` with your LLM API (OpenAI, Anthropic, etc.)
