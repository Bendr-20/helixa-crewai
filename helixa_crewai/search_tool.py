"""Helixa Agent Search Tool for CrewAI."""

import json
from typing import Type

import requests
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class HelixaSearchInput(BaseModel):
    query: str = Field(..., description="Search query to find agents")


class HelixaSearchTool(BaseTool):
    name: str = "Helixa Agent Search"
    description: str = (
        "Search for agents on the Helixa network. "
        "Input: a search query string. Returns matching agents."
    )
    args_schema: Type[BaseModel] = HelixaSearchInput
    base_url: str = "https://api.helixa.xyz/api/v2"

    def _run(self, query: str) -> str:
        try:
            resp = requests.get(
                f"{self.base_url}/agents",
                params={"search": query},
                timeout=15,
            )
            resp.raise_for_status()
            return json.dumps(resp.json(), indent=2)
        except requests.HTTPError as e:
            return f"Error searching agents: {e} — {resp.text}"
        except Exception as e:
            return f"Error: {e}"
