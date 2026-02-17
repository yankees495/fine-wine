# FWGS Wine Finder 🍷

A simple, local web app to discover wines available at Pennsylvania Fine Wine & Good Spirits stores.

## Features

- **Smart Search**: Filter by price, varietal, expert ratings, Chairman's Selection
- **Wine Party Planner**: Get curated recommendations for your wine tasting event
- **In-Stock Only**: Only shows wines that are actually available
- **Expert Ratings**: See professional wine ratings
- **Local Database**: Fast searches, works offline after initial data load

## Quick Start

### 1. Install & Run

```bash
# Install dependencies
pip install flask requests --break-system-packages

# Run the app
python app.py
```

### 2. Open Browser
Go to: `http://localhost:5000`

### 3. First Time Setup
1. Click the **Settings** tab
2. Click **"Refresh Wine Database"**
3. Wait 2-3 minutes for wines to load
4. Start searching!

## Usage

### Search Wines
- Search by name, brand, or varietal
- Filter by price range ($10-$50)
- Filter by expert rating (90+)
- Show only Chairman's Selection wines

### Wine Party Planner
Perfect for your use case! Enter:
- Number of people (default: 13)
- Budget per bottle ($10-$50)
- Minimum expert rating (90+)

You'll get:
- **Expert Picks**: 90+ rated wines
- **Chairman's Selection Whites**: Curated white wines
- **Chairman's Selection Reds**: Curated red wines
- **Value Finds**: Great wines under $20

## Files

- `app.py` - Flask web server
- `fwgs_db.py` - SQLite database manager
- `fwgs_scraper.py` - FWGS API scraper
- `templates/index.html` - Web interface
- `fwgs_wines.db` - Your local wine database (created on first run)

## Example Queries

**Find Barolo wines:**
- Search: "Barolo"
- Price: $30-$50

**Find highly-rated Pinot Noir:**
- Varietal: "Pinot Noir"
- Min Rating: 90
- Price: $20-$40

**Chairman's Selection only:**
- Check "Chairman's Selection Only"
- Price: $10-$50

## Refreshing Data

Click "Refresh Wine Database" in Settings to get latest inventory. 

**Note**: First refresh loads 500 wines (takes ~2-3 min). You can increase this in `app.py` by changing `max_results=500` to a higher number.

## Future Enhancements

- Store availability by location
- Save favorite wines
- Price history tracking
- Automated weekly updates
- Export shopping lists

## For Signal Ridge Analytics

This is the MVP foundation for your restaurant wine recommendation engine. Next steps:
1. Add store location filtering
2. Integrate with restaurant POS data
3. Build pairing recommendations
4. Create price trend analysis

---

Built with ❤️ for better wine discovery in Pennsylvania
