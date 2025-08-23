import json
from typing import Any, Dict

def get_research_papers_from_data(index: int) -> Dict[str, Any]:
    with open("research.mock.json", "r") as f:
        data = json.load(f)
    return data[index]

if __name__ == "__main__":
    print(get_research_papers_from_data(0))