"""Helixa Agent Lookup Tool for CrewAI."""

import json
from typing import Type

import requests
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class HelixaAgentLookupInput(BaseModel):
    agent_id: str = Field(..., description="Agent ID or wallet address to look up")


class HelixaAgentLookupTool(BaseTool):
    name: str = "Helixa Agent Lookup"
    description: str = (
        "Look up an agent's identity on the Helixa network. "
        "Input: an agent ID or Ethereum address. Returns agent profile information."
    )
    args_schema: Type[BaseModel] = HelixaAgentLookupInput
    base_url: str = "https://api.helixa.xyz/api/v2"

    def _run(self, agent_id: str) -> str:
        try:
            resp = requests.get(f"{self.base_url}/agent/{agent_id}", timeout=15)
            resp.raise_for_status()
            return json.dumps(resp.json(), indent=2)
        except requests.HTTPError as e:
            return f"Error looking up agent: {e} — {resp.text}"
        except Exception as e:
            return f"Error: {e}"
