#!/usr/bin/env python3
"""
FWGS Wine Finder - Simple web app for discovering wines
Run with: python app.py
Then open: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from fwgs_db import FWGSDatabase
from fwgs_scraper import FWGSScraper
import os

app = Flask(__name__)
db = FWGSDatabase()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/search')
def search():
    """Search wines API endpoint"""
    # Get query parameters
    search_term = request.args.get('q', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    min_rating = request.args.get('min_rating', type=float)
    varietal = request.args.get('varietal', '')
    chairmans_only = request.args.get('chairmans_only') == 'true'
    
    # Search database
    results = db.search_wines(
        search_term=search_term if search_term else None,
        min_price=min_price,
        max_price=max_price,
        min_rating=min_rating,
        varietal=varietal if varietal else None,
        chairmans_only=chairmans_only,
        in_stock_only=True,
        limit=100
    )
    
    return jsonify(results)

@app.route('/api/wine-party')
def wine_party():
    """Get wine party recommendations"""
    num_people = request.args.get('people', 13, type=int)
    min_budget = request.args.get('min_budget', 10, type=float)
    max_budget = request.args.get('max_budget', 50, type=float)
    min_rating = request.args.get('min_rating', 90, type=float)
    
    recommendations = db.get_wine_party_recommendations(
        num_people=num_people,
        budget_per_bottle=(min_budget, max_budget),
        min_expert_rating=min_rating
    )
    
    return jsonify(recommendations)

@app.route('/api/refresh-data')
def refresh_data():
    """Refresh wine data from FWGS (takes a while!)"""
    try:
        scraper = FWGSScraper(rate_limit_delay=1.0)
        
        # Get first 500 wines to start (you can increase this)
        products = scraper.get_all_wine(max_results=500)
        
        # Store in database
        db.bulk_insert_products(products)
        
        return jsonify({
            'status': 'success',
            'message': f'Loaded {len(products)} wines into database'
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.environ.get('DEBUG', 'False') == 'True')
