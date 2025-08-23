import json
from typing import Any, Dict

def get_research_papers_from_data(paper_id: str) -> Dict[str, Any]:
    with open("research.mock.json", "r") as f:
        data = json.load(f)
    
    for paper in data:
        if paper["id"] == paper_id:
            return paper

if __name__ == "__main__":
    print(get_research_papers_from_data(0))