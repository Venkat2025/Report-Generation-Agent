"""
Query Agent - Specialized in querying the database
"""

import sqlite3
from typing import Dict, Any, List
from agents.base_agent import BaseAgent


class QueryAgent(BaseAgent):

    def __init__(self, db_path="retail_banking.db"):

        super().__init__("QueryAgent", "Database Query Specialist")
        self.db_path = db_path

    async def execute(self, task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:

        self.log(f"Processing question: {task}")

        sql_query = await self._generate_sql(task)

        self.log(f"Generated SQL: {sql_query}")

        results = await self._execute_query(sql_query)

        return {
            "sql_query": sql_query,
            "query_results": results
        }

    async def _generate_sql(self, question: str):

        schema_info = self._get_schema_info()

        system_prompt = """You are a SQL expert.
Convert natural language question to SQLite SQL query.
Return ONLY SQL query."""

        prompt = f"""
Database Schema:
{schema_info}

Question:
{question}
"""

        sql = await self._call_llm(prompt, system_prompt)

        sql = sql.replace("```sql", "").replace("```", "").strip()

        return sql

    async def _execute_query(self, sql: str):

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        try:

            cursor.execute(sql)

            rows = cursor.fetchall()

            return [dict(row) for row in rows]

        except Exception as e:

            self.log(str(e))

            return [{"error": str(e)}]

        finally:
            conn.close()

    def _get_schema_info(self):

        return """
customers(customer_id, first_name, last_name, email)
accounts(account_id, customer_id, balance)
transactions(transaction_id, account_id, amount)
"""