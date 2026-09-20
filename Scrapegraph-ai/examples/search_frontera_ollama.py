"""
Search for 'comunicados de frontera' using Ollama (free, local)
"""
from scrapegraphai.graphs import SearchGraph

# Configuration for Ollama
graph_config = {
    "llm": {
        "model": "ollama/llama2",
        "api_base": "http://localhost:11434",
        "temperature": 0.7,
    },
    "verbose": True,
    "headless": True,
}

# Create the SearchGraph
search_graph = SearchGraph(
    prompt="Find all mentions and reports about 'comunicados de frontera' (border reports/communications)",
    config=graph_config,
)

# Run the search
result = search_graph.run()

print("\n=== SEARCH RESULTS ===\n")
print(result)
