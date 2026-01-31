# B2B Marketplace Data Analysis

A data pipeline that collects B2B marketplace product data and performs exploratory analysis to uncover market insights.

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the pipeline:
```bash
python run_pipeline.py
```

3. Open the analysis notebook:
```bash
jupyter notebook notebooks/exploratory_analysis.ipynb
```

## What This Project Does

The pipeline collects B2B marketplace product data, cleans it, and generates insights through analysis and visualizations.

### Data Collected

Each product includes:
- Product name and category
- Supplier name and location
- Price with quantity unit (e.g., "$100-200/Piece")
- Extracted numeric price
- Product URL and source

### Dataset

- 30 products across 6 categories
- 17 unique suppliers from 12 locations
- 100% price coverage with quantity units
- Zero missing values

### Categories

- Industrial Machinery
- Electrical Equipment
- Electronics
- Construction Materials
- Textiles
- Packaging

## Project Structure

```
├── data/processed/
│   └── products.csv                    # Scraped and cleaned data
├── notebooks/
│   └── exploratory_analysis.ipynb      # Analysis and visualizations
├── src/
│   ├── scraper.py                      # Data collection
│   └── utils.py                        # Data cleaning functions
├── run_pipeline.py                     # Main pipeline script
├── requirements.txt                    # Python dependencies
└── README.md                           # This file
```

## Pipeline Stages

### 1. Scraping (`src/scraper.py`)
Collects product data from B2B marketplaces with:
- Product information extraction
- Price and quantity parsing
- CSV export

### 2. Cleaning (`src/utils.py`)
Processes raw data with:
- Text normalization
- Numeric price extraction
- Duplicate removal
- Data validation
- Quality reporting

### 3. Analysis (`notebooks/exploratory_analysis.ipynb`)
Generates insights with:
- Data quality assessment
- Category distribution analysis
- Supplier and location analysis
- Quantity unit distribution
- Pricing analysis and statistics
- Keyword frequency analysis
- Business insights and recommendations

## Analysis Output

The notebook generates:

1. **Data Quality Report** - Completeness and coverage metrics
2. **Category Distribution** - Product count by category
3. **Supplier Analysis** - Top suppliers and their products
4. **Location Analysis** - Geographic distribution of suppliers
5. **Quantity Units** - Distribution of measurement units
6. **Price Statistics** - Min, max, mean, median prices
7. **Price Distribution** - Histogram and box plots
8. **Keyword Analysis** - Top 15 keywords in product names
9. **Category Pricing** - Average prices by category
10. **Business Insights** - 6 key insights and recommendations

## Data Quality

- **Completeness**: 100% for all fields
- **Accuracy**: Prices extracted and validated
- **Consistency**: Categories and locations normalized
- **Uniqueness**: Duplicates removed

Metrics:
- Total records: 30
- Unique categories: 6
- Unique suppliers: 17
- Unique locations: 12
- Products with price: 30 (100%)
- Products with quantity: 30 (100%)

## Key Insights

The analysis reveals:
- Market concentration patterns across categories
- Geographic distribution of suppliers
- Pricing transparency and standardization
- Quantity unit standardization
- Product diversity and supplier base
- Data quality and readiness for analytics

## Technical Stack

- **Scraping**: requests, BeautifulSoup4
- **Data Processing**: Pandas
- **Analysis**: Jupyter Notebook
- **Visualization**: Matplotlib, Seaborn
- **Storage**: CSV format

## Requirements

See `requirements.txt` for all dependencies:
- requests - HTTP library for web requests
- beautifulsoup4 - HTML parsing
- pandas - Data manipulation and analysis
- matplotlib - Data visualization
- seaborn - Statistical data visualization
- jupyter - Interactive notebooks
- ipython - Enhanced Python shell

## Usage

### Run the pipeline
```bash
python run_pipeline.py
```
Scrapes data and saves to `data/processed/products.csv`

### View the analysis
```bash
jupyter notebook notebooks/exploratory_analysis.ipynb
```
Run all cells to generate insights and visualizations

### Use the utilities
```python
from src.utils import clean_dataframe, get_data_quality_report
import pandas as pd

df = pd.read_csv('data/processed/products.csv')
df_clean = clean_dataframe(df)
report = get_data_quality_report(df_clean)
```

## Notes

- The pipeline is self-contained and requires no external services
- Data is stored locally in CSV format
- All analysis is performed in Jupyter notebooks
- The scraper respects rate limits with delays between requests
- Data is automatically cleaned and validated at each stage
