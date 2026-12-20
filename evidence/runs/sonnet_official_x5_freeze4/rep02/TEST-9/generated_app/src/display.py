from src.models import QueryResult
from typing import List

class ResultFormatter:
    def display_results(self, results: List[QueryResult]):
        print(f"Found {len(results)} relevant results:\n")
        print("=" * 80)
        
        for i, result in enumerate(results, 1):
            print(f"\nResult {i} (Score: {result.score:.2f})")
            print(f"Document: {result.file_path}")
            print(f"Position: Chunk {result.position}")
            print("-" * 80)
            
            preview = result.content[:300]
            if len(result.content) > 300:
                preview += "..."
            
            print(preview)
            print("=" * 80)
