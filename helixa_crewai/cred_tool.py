"""Helixa Cred Score Tool for CrewAI."""

import json
from typing import Type

import requests
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class HelixaCredInput(BaseModel):
    address: str = Field(..., description="Agent wallet address (0x...)")


class HelixaCredTool(BaseTool):
    name: str = "Helixa Cred Score"
    description: str = (
        "Check an agent's credibility score on the Helixa network. "
        "Input: an Ethereum address (0x...). Returns the agent's cred score and details."
    )
    args_schema: Type[BaseModel] = HelixaCredInput
    base_url: str = "https://api.helixa.xyz/api/v2"

    def _run(self, address: str) -> str:
        try:
            resp = requests.get(f"{self.base_url}/agent/{address}/cred", timeout=15)
            resp.raise_for_status()
            return json.dumps(resp.json(), indent=2)
        except requests.HTTPError as e:
            return f"Error fetching cred score: {e} — {resp.text}"
        except Exception as e:
            return f"Error: {e}"
