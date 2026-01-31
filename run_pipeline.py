#!/usr/bin/env python3

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'src'))

from scraper import run as run_scraper


def main():
    print("B2B Marketplace Data Pipeline")
    print("=" * 50)
    
    try:
        print("\nStep 1: Scraping B2B marketplace data...")
        result = run_scraper()
        
        if result:
            print(f"\nSuccess! Data saved to: {result}")
            print("\nNext steps:")
            print("1. Open notebooks/exploratory_analysis.ipynb")
            print("2. Run all cells to see the analysis")
        else:
            print("Failed to scrape data")
            return 1
            
    except Exception as e:
        print(f"Pipeline failed: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
