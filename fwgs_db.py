#!/usr/bin/env python3
"""
FWGS Wine Database Schema
Stores wine inventory with availability data
"""

import sqlite3
from datetime import datetime
from typing import List, Dict, Optional

class FWGSDatabase:
    """SQLite database for FWGS wine inventory"""
    
    def __init__(self, db_path: str = "fwgs_wines.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row  # Return dict-like rows
        self.create_tables()
    
    def create_tables(self):
        """Create database tables"""
        cursor = self.conn.cursor()
        
        # Products table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                brand TEXT,
                price REAL,
                sale_price REAL,
                size TEXT,
                type TEXT,
                category TEXT,
                varietal TEXT,
                region TEXT,
                vintage TEXT,
                abv TEXT,
                description TEXT,
                image_url TEXT,
                product_url TEXT,
                in_stock BOOLEAN,
                
                -- Expert ratings
                expert_rating REAL,
                expert_rating_source TEXT,
                
                -- Special designations
                is_chairmans_selection BOOLEAN DEFAULT 0,
                is_chairmans_spirits BOOLEAN DEFAULT 0,
                is_online_exclusive BOOLEAN DEFAULT 0,
                is_clearance BOOLEAN DEFAULT 0,
                is_sale BOOLEAN DEFAULT 0,
                
                -- Metadata
                last_updated TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Store availability table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS store_availability (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id TEXT NOT NULL,
                store_id TEXT NOT NULL,
                store_name TEXT,
                store_address TEXT,
                store_city TEXT,
                store_zip TEXT,
                quantity INTEGER,
                last_checked TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products (product_id),
                UNIQUE(product_id, store_id)
            )
        """)
        
        # User preferences/notes table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id TEXT NOT NULL,
                rating INTEGER,
                notes TEXT,
                tags TEXT,  -- JSON array of tags
                purchased_date TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products (product_id)
            )
        """)
        
        # Create useful indexes
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_price ON products(price)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_type ON products(type)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_varietal ON products(varietal)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_expert_rating ON products(expert_rating)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_chairmans ON products(is_chairmans_selection)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_in_stock ON products(in_stock)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_store_product ON store_availability(store_id, product_id)")
        
        self.conn.commit()
    
    def upsert_product(self, product: Dict):
        """Insert or update a product"""
        cursor = self.conn.cursor()
        
        # Determine special flags from attributes
        description = product.get('description', '').lower()
        is_chairmans = 'chairman' in description or product.get('is_chairmans_selection', False)
        
        cursor.execute("""
            INSERT OR REPLACE INTO products (
                product_id, name, brand, price, sale_price, size, type, category,
                varietal, region, vintage, abv, description, image_url, product_url,
                in_stock, is_chairmans_selection, is_sale, last_updated
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            product['product_id'],
            product.get('name'),
            product.get('brand'),
            product.get('price'),
            product.get('sale_price'),
            product.get('size'),
            product.get('type'),
            product.get('category'),
            product.get('varietal'),
            product.get('region'),
            product.get('vintage'),
            product.get('abv'),
            product.get('description'),
            product.get('image_url'),
            product.get('product_url'),
            product.get('in_stock', False),
            is_chairmans,
            product.get('sale_price') is not None and product.get('sale_price') < product.get('price', 999999),
            datetime.now()
        ))
        
        self.conn.commit()
    
    def bulk_insert_products(self, products: List[Dict]):
        """Bulk insert multiple products"""
        for product in products:
            self.upsert_product(product)
    
    def search_wines(
        self,
        search_term: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        min_rating: Optional[float] = None,
        varietal: Optional[str] = None,
        chairmans_only: bool = False,
        in_stock_only: bool = True,
        limit: int = 100
    ) -> List[Dict]:
        """Search wines with filters"""
        
        query = "SELECT * FROM products WHERE 1=1"
        params = []
        
        if search_term:
            query += " AND (name LIKE ? OR brand LIKE ? OR varietal LIKE ?)"
            search_pattern = f"%{search_term}%"
            params.extend([search_pattern, search_pattern, search_pattern])
        
        if min_price is not None:
            query += " AND price >= ?"
            params.append(min_price)
        
        if max_price is not None:
            query += " AND price <= ?"
            params.append(max_price)
        
        if min_rating is not None:
            query += " AND expert_rating >= ?"
            params.append(min_rating)
        
        if varietal:
            query += " AND varietal LIKE ?"
            params.append(f"%{varietal}%")
        
        if chairmans_only:
            query += " AND is_chairmans_selection = 1"
        
        if in_stock_only:
            query += " AND in_stock = 1"
        
        query += f" ORDER BY price ASC LIMIT {limit}"
        
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        
        return [dict(row) for row in cursor.fetchall()]
    
    def get_wine_party_recommendations(
        self,
        num_people: int = 13,
        budget_per_bottle: tuple = (10, 50),
        min_expert_rating: float = 90
    ) -> Dict[str, List[Dict]]:
        """
        Get recommendations for a wine tasting party
        Returns a mix of highly-rated wines and Chairman's Selections
        """
        
        recommendations = {
            'expert_picks': [],  # 90+ rated wines
            'chairmans_whites': [],  # Chairman's Selection whites
            'chairmans_reds': [],  # Chairman's Selection reds
            'value_finds': []  # Good wines under $20
        }
        
        cursor = self.conn.cursor()
        
        # Expert picks (90+ rating)
        cursor.execute("""
            SELECT * FROM products
            WHERE expert_rating >= ?
            AND price BETWEEN ? AND ?
            AND in_stock = 1
            ORDER BY expert_rating DESC, price ASC
            LIMIT 10
        """, (min_expert_rating, budget_per_bottle[0], budget_per_bottle[1]))
        recommendations['expert_picks'] = [dict(row) for row in cursor.fetchall()]
        
        # Chairman's Selection Whites
        cursor.execute("""
            SELECT * FROM products
            WHERE is_chairmans_selection = 1
            AND type LIKE '%White%'
            AND price BETWEEN ? AND ?
            AND in_stock = 1
            ORDER BY price ASC
            LIMIT 5
        """, (budget_per_bottle[0], budget_per_bottle[1]))
        recommendations['chairmans_whites'] = [dict(row) for row in cursor.fetchall()]
        
        # Chairman's Selection Reds
        cursor.execute("""
            SELECT * FROM products
            WHERE is_chairmans_selection = 1
            AND type LIKE '%Red%'
            AND price BETWEEN ? AND ?
            AND in_stock = 1
            ORDER BY price ASC
            LIMIT 5
        """, (budget_per_bottle[0], budget_per_bottle[1]))
        recommendations['chairmans_reds'] = [dict(row) for row in cursor.fetchall()]
        
        # Value finds (under $20, decent ratings if available)
        cursor.execute("""
            SELECT * FROM products
            WHERE price < 20
            AND price >= ?
            AND (expert_rating >= 85 OR expert_rating IS NULL)
            AND in_stock = 1
            ORDER BY COALESCE(expert_rating, 0) DESC, price ASC
            LIMIT 8
        """, (budget_per_bottle[0],))
        recommendations['value_finds'] = [dict(row) for row in cursor.fetchall()]
        
        return recommendations
    
    def close(self):
        """Close database connection"""
        self.conn.close()
