"""
Analysis Agent
"""

from typing import Dict, Any, List
from agents.base_agent import BaseAgent
import json


class AnalysisAgent(BaseAgent):

    def __init__(self):

        super().__init__("AnalysisAgent", "Data Analysis Specialist")

    async def execute(self, task: str, context: Dict[str, Any] = None):

        self.log("Analyzing results")

        query_results = context.get("query_results", [])

        if not query_results:

            return {
                "analysis": "No results found",
                "summary": "No data available"
            }

        analysis = await self._analyze_results(task, query_results)

        summary = await self._generate_summary(task, analysis)

        return {
            "analysis": analysis,
            "summary": summary
        }

    async def _analyze_results(self, question: str, results: List[Dict[str, Any]]):

        sample = results[:50]

        prompt = f"""
Question:
{question}

Results:
{json.dumps(sample, indent=2)}

Provide insights.
"""

        return await self._call_llm(prompt)

    async def _generate_summary(self, question: str, analysis: str):

        prompt = f"""
Question:
{question}

Analysis:
{analysis}

Write executive summary.
"""

        return await self._call_llm(prompt)