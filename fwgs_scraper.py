#!/usr/bin/env python3
"""
FWGS Inventory Scraper
Uses the official FWGS search API to retrieve product data
"""

import requests
import json
import time
import csv
from datetime import datetime
from typing import List, Dict, Optional
import argparse

class FWGSScraper:
    """Scraper for Fine Wine & Good Spirits inventory"""
    
    BASE_URL = "https://www.finewineandgoodspirits.com"
    API_ENDPOINT = "/ccstore/v1/assembler/pages/Default/osf/catalog"
    
    # Headers to mimic a browser
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'X-CCProfileType': 'storefrontUI',
        'X-CCSite': 'siteUS',
        'X-CCAsset-Language': 'en',
        'X-CCPriceListGroup': 'defaultPriceGroup'
    }
    
    def __init__(self, rate_limit_delay: float = 1.0):
        """
        Initialize scraper
        
        Args:
            rate_limit_delay: Delay between requests in seconds
        """
        self.rate_limit_delay = rate_limit_delay
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
    
    def search_products(
        self, 
        search_term: str = "", 
        category_filter: Optional[str] = None,
        max_results: Optional[int] = None,
        sort_by: str = "product.analytics.quantitySold30d|1"  # Most popular
    ) -> List[Dict]:
        """
        Search for products
        
        Args:
            search_term: Search query (e.g., "Barolo", "Bourbon")
            category_filter: Category ID filter (e.g., "001" for wine, "120" for spirits)
            max_results: Maximum number of results to return
            sort_by: Sort parameter
                - "product.analytics.quantitySold30d|1" - Most Popular
                - "B2CProduct.b2c_freightIncludedActivePrice|0" - Price: Low to High
                - "B2CProduct.b2c_freightIncludedActivePrice|1" - Price: High to Low
                - "product.displayName|0" - Name: A to Z
        
        Returns:
            List of product dictionaries
        """
        all_products = []
        page = 0
        results_per_page = 60  # Max per request
        
        while True:
            # Build URL parameters
            params = {
                'No': page * results_per_page,
                'Nrpp': results_per_page,
                'Nr': 'record.type:product',
                'Ns': sort_by
            }
            
            if search_term:
                params['Ntt'] = search_term
            
            if category_filter:
                params['N'] = category_filter
            
            print(f"Fetching page {page + 1} (offset: {params['No']})...")
            
            try:
                response = self.session.get(
                    f"{self.BASE_URL}{self.API_ENDPOINT}",
                    params=params,
                    timeout=30
                )
                response.raise_for_status()
                
                data = response.json()
                
                # Extract products from response
                results = data.get('results', {})
                records = results.get('records', [])
                total_results = results.get('totalNumRecs', 0)
                
                if not records:
                    break
                
                # Process each record
                for record in records:
                    product = self._parse_product(record)
                    if product:
                        all_products.append(product)
                
                print(f"  Found {len(records)} products (total so far: {len(all_products)}/{total_results})")
                
                # Check if we've hit max_results
                if max_results and len(all_products) >= max_results:
                    all_products = all_products[:max_results]
                    break
                
                # Check if we've reached the end
                if len(all_products) >= total_results:
                    break
                
                page += 1
                time.sleep(self.rate_limit_delay)  # Be respectful
                
            except Exception as e:
                print(f"Error fetching page {page}: {e}")
                break
        
        return all_products
    
    def _parse_product(self, record: Dict) -> Optional[Dict]:
        """Parse a product record into a clean dictionary"""
        try:
            attributes = record.get('attributes', {})
            
            # Extract key fields
            product = {
                'product_id': record.get('repositoryId'),
                'name': attributes.get('product.displayName', [''])[0],
                'brand': attributes.get('product.brand', [''])[0],
                'price': attributes.get('sku.activePrice', [None])[0],
                'sale_price': attributes.get('sku.salePrice', [None])[0],
                'size': attributes.get('product.b2c_size', [''])[0],
                'type': attributes.get('product.x_typeDisplay', [''])[0],
                'category': attributes.get('product.b2c_category', [''])[0],
                'varietal': attributes.get('product.b2c_varietal', [''])[0],
                'region': attributes.get('product.b2c_region', [''])[0],
                'vintage': attributes.get('product.b2c_vintage', [''])[0],
                'abv': attributes.get('product.b2c_abv', [''])[0],
                'description': attributes.get('product.longDescription', [''])[0],
                'image_url': attributes.get('product.primaryFullImageURL', [''])[0],
                'in_stock': attributes.get('sku.x_inStock', [False])[0],
                'product_url': f"https://www.finewineandgoodspirits.com{record.get('detailsAction', {}).get('link', '')}",
            }
            
            return product
            
        except Exception as e:
            print(f"Error parsing product: {e}")
            return None
    
    def get_all_wine(self, max_results: Optional[int] = None) -> List[Dict]:
        """Get all wine products"""
        return self.search_products(category_filter="001", max_results=max_results)
    
    def get_all_spirits(self, max_results: Optional[int] = None) -> List[Dict]:
        """Get all spirits products"""
        return self.search_products(category_filter="120", max_results=max_results)
    
    def save_to_csv(self, products: List[Dict], filename: str):
        """Save products to CSV file"""
        if not products:
            print("No products to save")
            return
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=products[0].keys())
            writer.writeheader()
            writer.writerows(products)
        
        print(f"Saved {len(products)} products to {filename}")
    
    def save_to_json(self, products: List[Dict], filename: str):
        """Save products to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(products, f, indent=2, ensure_ascii=False)
        
        print(f"Saved {len(products)} products to {filename}")


def main():
    parser = argparse.ArgumentParser(description='Scrape FWGS inventory')
    parser.add_argument('--search', type=str, help='Search term (e.g., "Barolo", "Bourbon")')
    parser.add_argument('--category', type=str, choices=['wine', 'spirits'], 
                       help='Category to scrape')
    parser.add_argument('--max', type=int, help='Maximum number of products to retrieve')
    parser.add_argument('--output', type=str, default='fwgs_inventory.csv', 
                       help='Output filename (csv or json)')
    parser.add_argument('--delay', type=float, default=1.0, 
                       help='Delay between requests in seconds')
    
    args = parser.parse_args()
    
    scraper = FWGSScraper(rate_limit_delay=args.delay)
    
    # Determine what to scrape
    if args.category == 'wine':
        print("Scraping all wine products...")
        products = scraper.get_all_wine(max_results=args.max)
    elif args.category == 'spirits':
        print("Scraping all spirits products...")
        products = scraper.get_all_spirits(max_results=args.max)
    elif args.search:
        print(f"Searching for: {args.search}")
        products = scraper.search_products(search_term=args.search, max_results=args.max)
    else:
        print("Please specify --search, --category wine, or --category spirits")
        return
    
    # Save results
    if args.output.endswith('.json'):
        scraper.save_to_json(products, args.output)
    else:
        scraper.save_to_csv(products, args.output)
    
    print(f"\n✅ Complete! Retrieved {len(products)} products")


if __name__ == "__main__":
    main()
