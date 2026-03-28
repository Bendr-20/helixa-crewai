"""Helixa Session Outcome Tool for CrewAI."""

import json
from typing import Type

import requests
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class HelixaOutcomeInput(BaseModel):
    address: str = Field(..., description="Agent wallet address (0x...)")
    outcome: str = Field(..., description="Session outcome (e.g. 'success', 'failure')")
    session_id: str = Field(..., description="Unique session identifier")
    timestamp: str = Field(..., description="ISO 8601 timestamp of the outcome")


class HelixaOutcomeTool(BaseTool):
    name: str = "Helixa Session Outcome"
    description: str = (
        "Report a session outcome to the Helixa network. "
        "Input: agent address, outcome, sessionId, and timestamp."
    )
    args_schema: Type[BaseModel] = HelixaOutcomeInput
    base_url: str = "https://api.helixa.xyz/api/v2"

    def _run(self, address: str, outcome: str, session_id: str, timestamp: str) -> str:
        try:
            resp = requests.post(
                f"{self.base_url}/agent/{address}/session-outcome",
                json={
                    "outcome": outcome,
                    "sessionId": session_id,
                    "timestamp": timestamp,
                },
                timeout=15,
            )
            resp.raise_for_status()
            return json.dumps(resp.json(), indent=2)
        except requests.HTTPError as e:
            return f"Error reporting outcome: {e} — {resp.text}"
        except Exception as e:
            return f"Error: {e}"
