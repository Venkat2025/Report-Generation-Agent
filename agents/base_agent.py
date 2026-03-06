"""
Base Agent Class for Multi-Agent Framework
"""
from abc import ABC, abstractmethod
from typing import Dict, Any
from langchain_ollama import ChatOllama


class BaseAgent(ABC):

    def __init__(self, name: str, role: str):

        self.name = name
        self.role = role

        self.llm = ChatOllama(
            model="llama3",
            temperature=0.3
        )

        self.tools = []
        self.conversation_history = []

    @abstractmethod
    async def execute(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        pass

    async def _call_llm(self, prompt: str, system_prompt: str = None):

        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        else:
            full_prompt = prompt

        response = self.llm.invoke(full_prompt)

        return response.content

    def log(self, message: str):
        print(f"[{self.name}] {message}")