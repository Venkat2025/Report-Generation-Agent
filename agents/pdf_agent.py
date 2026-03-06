"""
PDF Generation Agent - Generates professional analytics report
"""

from typing import Dict, Any
from agents.base_agent import BaseAgent

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch

from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd
import os


class PDFAgent(BaseAgent):

    def __init__(self, output_dir="pdf_outputs"):

        super().__init__("PDFAgent", "PDF Report Generator")

        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    async def execute(self, task: str, context: Dict[str, Any] = None):

        question = task
        summary = context.get("summary", "")
        analysis = context.get("analysis", "")
        results = context.get("query_results", [])
        sql_query = context.get("sql_query", "")

        pdf_path = await self._generate_pdf(
            question,
            summary,
            analysis,
            results,
            sql_query
        )

        return {"pdf_path": pdf_path}

    async def _generate_pdf(self, question, summary, analysis, query_results, sql_query):

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filename = f"query_summary_{timestamp}.pdf"
        filepath = os.path.join(self.output_dir, filename)

        doc = SimpleDocTemplate(filepath, pagesize=letter)

        styles = getSampleStyleSheet()

        story = []

        story.append(Paragraph("Query Analysis Report", styles['Title']))
        story.append(Spacer(1,10))

        story.append(
            Paragraph(
                f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                styles['Normal']
            )
        )

        story.append(Spacer(1,20))

        story.append(Paragraph("<b>Question Asked</b>", styles['Heading2']))
        story.append(Paragraph(question, styles['Normal']))
        story.append(Spacer(1,20))

        # Summary
        if summary:
            story.append(Paragraph("<b>Executive Summary</b>", styles['Heading2']))
            story.append(Paragraph(summary, styles['Normal']))
            story.append(Spacer(1,20))

        # Analysis
        if analysis:
            story.append(Paragraph("<b>Detailed Analysis</b>", styles['Heading2']))
            story.append(Paragraph(analysis.replace("\n","<br/>"), styles['Normal']))
            story.append(Spacer(1,20))

        # SQL Query
        if sql_query:
            story.append(Paragraph("<b>SQL Query Executed</b>", styles['Heading2']))
            story.append(
                Paragraph(
                    f'<font name="Courier">{sql_query}</font>',
                    styles['Normal']
                )
            )
            story.append(Spacer(1,20))

        # Query Results Table
        if query_results:

            story.append(Paragraph("<b>Query Results</b>", styles['Heading2']))

            columns = list(query_results[0].keys())

            table_data = [columns]

            for row in query_results:
                table_data.append([str(row.get(col,"")) for col in columns])

            table = Table(table_data)

            table.setStyle(TableStyle([
                ("BACKGROUND",(0,0),(-1,0),colors.darkblue),
                ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                ("GRID",(0,0),(-1,-1),1,colors.grey),
                ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
            ]))

            story.append(table)

            story.append(Spacer(1,20))

        # Chart
        if query_results and len(query_results[0].keys()) >= 2:

            df = pd.DataFrame(query_results)

            x = df.columns[0]
            y = df.columns[-1]

            chart_path = os.path.join(self.output_dir,"chart.png")

            plt.figure(figsize=(6,4))
            plt.bar(df[x].astype(str), df[y])
            plt.xticks(rotation=45)
            plt.tight_layout()

            plt.savefig(chart_path)
            plt.close()

            story.append(Paragraph("<b>Data Visualization</b>", styles['Heading2']))
            story.append(Image(chart_path,width=400,height=250))

        doc.build(story)

        return filepath