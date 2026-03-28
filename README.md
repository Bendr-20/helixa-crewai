# helixa-crewai

CrewAI tools for the [Helixa](https://helixa.xyz) agent credibility network.

## Install

```bash
pip install helixa-crewai
```

## Tools

| Tool | Description |
|------|-------------|
| `HelixaCredTool` | Check an agent's credibility score |
| `HelixaAgentLookupTool` | Look up agent identity by ID or address |
| `HelixaSearchTool` | Search for agents |
| `HelixaOutcomeTool` | Report a session outcome |

## Usage

```python
from crewai import Agent
from helixa_crewai import HelixaCredTool, HelixaAgentLookupTool, HelixaSearchTool

agent = Agent(
    role="Trust Analyst",
    goal="Evaluate agent credibility before collaboration",
    tools=[HelixaCredTool(), HelixaAgentLookupTool(), HelixaSearchTool()],
)
```

## API

All tools hit the Helixa API at `https://api.helixa.xyz/api/v2`.

### HelixaCredTool
- **Input:** `address` — Ethereum address (0x...)
- **Endpoint:** `GET /agent/{address}/cred`

### HelixaAgentLookupTool
- **Input:** `agent_id` — Agent ID or address
- **Endpoint:** `GET /agent/{id}`

### HelixaSearchTool
- **Input:** `query` — Search string
- **Endpoint:** `GET /agents?search=query`

### HelixaOutcomeTool
- **Input:** `address`, `outcome`, `session_id`, `timestamp`
- **Endpoint:** `POST /agent/{address}/session-outcome`

## License

MIT
