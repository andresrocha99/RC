"""
Extract structured data about border communications/reports
"""
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from scrapegraphai.graphs import SmartScraper
from scrapegraphai.utils import prettify_exec_info

load_dotenv()

# Define schema for border communications
class BorderReport(BaseModel):
    title: str = Field(description="Title of the report or mention")
    source: str = Field(description="Source or publication")
    date: str = Field(description="Date of the report")
    summary: str = Field(description="Brief summary of the communication")
    location: str = Field(description="Border location mentioned")
    key_points: list[str] = Field(description="Key points or findings")

class BorderReports(BaseModel):
    reports: list[BorderReport] = Field(description="List of border reports found")
    total_found: int = Field(description="Total number of reports found")

# Configuration
graph_config = {
    "llm": {
        "api_key": os.getenv("OPENAI_API_KEY"),
        "model": "gpt-4o-mini",
    },
    "verbose": True,
}

# Websites to scrape (you can add more)
sources = [
    "https://www.google.com/search?q=comunicados+de+frontera",
    "https://www.bbc.com/mundo",
    "https://www.infobae.com",
]

print("🔍 Searching for border communications mentions...\n")

for url in sources[:1]:  # Start with first source
    print(f"📍 Scraping: {url}\n")

    smart_scraper = SmartScraper(
        prompt="""Find all mentions and reports about border communications (comunicados de frontera).
        Extract the title, source, date, summary, location, and key points for each report found.
        Focus on official communications and verified reports.""",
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
        print(f"❌ Error scraping {url}: {str(e)}\n")
        print("Execution info:")
        print(prettify_exec_info(smart_scraper.last_result))
