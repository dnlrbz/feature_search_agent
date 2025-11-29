#!/usr/bin/env python3
"""
Simple test script to run the Feature Search Agent.
"""

from dotenv import load_dotenv
from feature_search_agent.search_tool import search_github_repository
from pprint import pprint

# Load environment variables
load_dotenv()

if __name__ == "__main__":
    print("🔍 Searching Angular GitHub for feature PRs...\n")

    try:
        results = search_github_repository()
        print(f"✅ Found {len(results)} feature PRs:\n")

        for i, pr in enumerate(results, 1):
            print(f"\n{i}. {pr['title']}")
            print(f"   URL: {pr['url']}")
            if pr.get('description'):
                desc_preview = pr['description'][:200] + "..." if len(pr['description']) > 200 else pr['description']
                print(f"   Description: {desc_preview}")
            print("-" * 80)

    except Exception as e:
        print(f"❌ Error: {e}")

