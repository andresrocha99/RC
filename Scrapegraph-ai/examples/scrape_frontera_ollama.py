"""
Extract border communications using Ollama (free, local)
"""
from pydantic import BaseModel, Field
from scrapegraphai.graphs import SmartScraper
from scrapegraphai.utils import prettify_exec_info

# Define schema for border communications
class BorderReport(BaseModel):
    title: str = Field(description="Title of the report")
    source: str = Field(description="Source or publication")
    date: str = Field(description="Date of the report")
    summary: str = Field(description="Brief summary")
    location: str = Field(description="Border location")
    key_points: list[str] = Field(description="Key findings")

class BorderReports(BaseModel):
    reports: list[BorderReport] = Field(description="List of border reports")
    total_found: int = Field(description="Total reports found")

# Configuration for Ollama (local, free)
graph_config = {
    "llm": {
        "model": "ollama/mistral",  # or llama2, neural-chat, etc
        "api_base": "http://localhost:11434",
        "temperature": 0.5,
    },
    "verbose": True,
}

# Example URL to scrape
url = "https://www.bbc.com/mundo"

print("🔍 Scraping border communications with Ollama...\n")
print(f"📍 Source: {url}\n")

smart_scraper = SmartScraper(
    prompt="""Find mentions about 'comunicados de frontera' (border communications/reports).
    Extract title, source, date, summary, location, and key points for each report.""",
    source=url,
    schema=BorderReports,
    config=graph_config,
)

try:
    result = smart_scraper.run()

    print("=== EXTRACTED REPORTS ===\n")
    if hasattr(result, 'reports'):
        for i, report in enumerate(result.reports, 1):
            print(f"📄 Report {i}")
            print(f"  Title: {report.title}")
            print(f"  Source: {report.source}")
            print(f"  Date: {report.date}")
            print(f"  Location: {report.location}")
            print(f"  Summary: {report.summary}")
            print(f"  Key Points: {', '.join(report.key_points)}")
            print()

    print(f"✅ Total reports found: {result.total_found}")

except Exception as e:
    print(f"❌ Error: {str(e)}\n")
    if hasattr(smart_scraper, 'last_result'):
        print("Execution details:")
        print(prettify_exec_info(smart_scraper.last_result))
