import re
import pandas as pd


def clean_text(text):
    """Clean and normalize text data"""
    if not text:
        return None
    
    # Remove extra whitespace
    text = ' '.join(str(text).split())
    
    # Remove special characters but keep important ones
    text = re.sub(r'[\n\r\t]', ' ', text)
    
    return text.strip() if text.strip() else None


def extract_price(price_text):
    """Extract numeric price from price text"""
    if not price_text:
        return None
    
    price_text = str(price_text)
    
    # Look for price patterns (USD, INR, etc.)
    patterns = [
        r'\$\s*([\d,]+(?:\.\d{2})?)',
        r'₹\s*([\d,]+(?:\.\d{2})?)',
        r'Rs\.?\s*([\d,]+(?:\.\d{2})?)',
        r'INR\s*([\d,]+(?:\.\d{2})?)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, price_text)
        if match:
            try:
                price_str = match.group(1).replace(',', '')
                return float(price_str)
            except ValueError:
                continue
    
    return None


def extract_location(location_text):
    """Extract and normalize location"""
    if not location_text:
        return None
    
    location = clean_text(location_text)
    
    # Remove common suffixes
    location = re.sub(r',\s*(India|IN|China|CN|USA|US)$', '', location, flags=re.I)
    
    return location


def normalize_category(category):
    """Normalize category names"""
    if not category:
        return None
    
    category = clean_text(category)
    
    # Standardize category names
    category_map = {
        'industrial machinery': 'Industrial Machinery',
        'electrical equipment': 'Electrical Equipment',
        'electronics': 'Electronics',
        'construction materials': 'Construction Materials',
        'textiles': 'Textiles',
        'packaging': 'Packaging',
    }
    
    category_lower = category.lower()
    for key, value in category_map.items():
        if key in category_lower:
            return value
    
    return category


def clean_dataframe(df):
    """Clean entire dataframe"""
    df = df.copy()
    
    # Clean text columns
    text_columns = ['product_name', 'supplier_name', 'supplier_location', 'category']
    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].apply(clean_text)
    
    # Normalize category
    if 'category' in df.columns:
        df['category'] = df['category'].apply(normalize_category)
    
    # Extract numeric prices if not already present
    if 'price_or_moq' in df.columns and 'price_numeric' not in df.columns:
        df['price_numeric'] = df['price_or_moq'].apply(extract_price)
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['product_name', 'category'], keep='first')
    
    # Remove rows with missing critical data
    df = df.dropna(subset=['product_name', 'category'])
    
    return df


def get_data_quality_report(df):
    """Generate data quality report"""
    report = {
        'total_records': len(df),
        'missing_values': df.isnull().sum().to_dict(),
        'unique_categories': df['category'].nunique() if 'category' in df.columns else 0,
        'unique_suppliers': df['supplier_name'].nunique() if 'supplier_name' in df.columns else 0,
        'unique_locations': df['supplier_location'].nunique() if 'supplier_location' in df.columns else 0,
        'products_with_price': df['price_numeric'].notna().sum() if 'price_numeric' in df.columns else 0,
        'products_with_quantity': df['quantity_unit'].notna().sum() if 'quantity_unit' in df.columns else 0,
    }
    
    return report
