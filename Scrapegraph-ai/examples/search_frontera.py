"""
Search for mentions about 'comunicados de frontera' on the web
"""
import os
from dotenv import load_dotenv
from scrapegraphai.graphs import SearchGraph

load_dotenv()

# Configuration
graph_config = {
    "llm": {
        "api_key": os.getenv("OPENAI_API_KEY"),
        "model": "gpt-4o-mini",
    },
    "verbose": True,
    "headless": True,
}

# Create the SearchGraph
search_graph = SearchGraph(
    prompt="Find all mentions and information about 'comandos de frontera' (border commands/military units)",
    config=graph_config,
)

# Run the search
result = search_graph.run()

print("\n=== SEARCH RESULTS ===\n")
print(result)
