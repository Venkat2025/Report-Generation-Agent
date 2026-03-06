"""
Orchestrator Agent using LangGraph
"""

from typing import Dict, Any
from langgraph.graph import StateGraph, END

from agents.query_agent import QueryAgent
from agents.analysis_agent import AnalysisAgent
from agents.pdf_agent import PDFAgent


class OrchestratorAgent:

    def __init__(self, db_path="retail_banking.db"):

        self.query_agent = QueryAgent(db_path)
        self.analysis_agent = AnalysisAgent()
        self.pdf_agent = PDFAgent()

        graph = StateGraph(dict)

        graph.add_node("query", self.query_node)
        graph.add_node("analysis", self.analysis_node)
        graph.add_node("pdf", self.pdf_node)

        graph.set_entry_point("query")

        graph.add_edge("query", "analysis")
        graph.add_edge("analysis", "pdf")
        graph.add_edge("pdf", END)

        self.workflow = graph.compile()

    async def query_node(self, state: Dict[str, Any]):

        result = await self.query_agent.execute(state["question"])

        state.update(result)

        return state

    async def analysis_node(self, state: Dict[str, Any]):

        result = await self.analysis_agent.execute(state["question"], state)

        state.update(result)

        return state

    async def pdf_node(self, state: Dict[str, Any]):

        result = await self.pdf_agent.execute(state["question"], state)

        state.update(result)

        return state

    async def execute(self, question: str):

        state = {"question": question}

        result = await self.workflow.ainvoke(state)

        return result

    def get_agent_status(self):

        return {
            "agents": [
                "QueryAgent",
                "AnalysisAgent",
                "PDFAgent"
            ]
        }