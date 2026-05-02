# Craigslist Computer Gigs Scraper

A professional Scrapy-based web crawler designed to extract computer gig listings from Craigslist across various US cities. This project includes advanced features such as automated spam detection, clean content extraction, and direct API integration for efficient data gathering.

## Features

- **Multi-City Support**: Automatically traverses Craigslist sites across the United States.
- **API Integration**: Leverages Craigslist's internal API for faster and more reliable posting discovery.
- **Spam Scoring System**: Built-in keyword-based scoring to identify and filter out common promotional or "spammy" listings.
- **Content Cleaning**: Advanced HTML processing using BeautifulSoup to remove noise (QR codes, print info, scripts) and provide human-readable text.
- **Throttling & Responsibility**: Pre-configured with `AutoThrottle` and download delays to ensure respectful crawling.
- **Database Ready**: Includes a SQL schema for structured data storage.

## Project Structure

```text
.
├── craigslist              # Scrapy project root
│   ├── spiders             # Spider definitions
│   │   └── cg.py           # Main Craigslist spider
│   ├── common.py           # Shared utilities and imports
│   ├── items.py            # Scrapy Item definitions
│   ├── middlewares.py      # Custom spider and downloader middlewares
│   ├── pipelines.py        # Data processing pipelines (PostgreSQL/SQLite/Excel)
│   └── settings.py         # Project settings
├── craigslist.sql          # Database schema for storage
└── scrapy.cfg              # Scrapy configuration file
```

## Requirements

- Python 3.8+
- Scrapy
- BeautifulSoup4
- (Optional) SQLite/PostgreSQL for data storage

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Soomrojb/craigslist.git
   cd craigslist
   ```

2. **Install dependencies**:
   ```bash
   pip install scrapy beautifulsoup4
   ```

3. **Database Setup**:
   Import the provided SQL schema into your database of choice:
   ```bash
   sqlite3 craigslist.db < craigslist.sql
   ```

## Usage

To run the main spider and start crawling:

```bash
scrapy crawl cg
```

### Exporting Data

You can export the scraped data directly to JSON or CSV using Scrapy's built-in functionality:

```bash
scrapy crawl cg -o output.json
```

## Configuration

Settings can be adjusted in `craigslist/settings.py` or within the spider's `custom_settings` in `craigslist/spiders/cg.py`.

- **Concurrency**: Managed via `CONCURRENT_REQUESTS`.
- **Delays**: Adjusted via `DOWNLOAD_DELAY` and `AUTOTHROTTLE_ENABLED`.
- **Spam Filtering**: Customize keywords and scores in `craigslist/spiders/cg.py`.

## Change Log

### [1.0.0] - 2026-05-02
- Initial release.
- Added `cg` spider with API support.
- Implemented `spam_score` logic.
- Added `clean_post_content` utility.
- Included `craigslist.sql` for data persistence.

## Disclaimer

This tool is for educational and research purposes only. Please ensure you comply with Craigslist's Terms of Service and `robots.txt` when using this software. Always crawl responsibly.

---
Created by [Janib Soomro](https://github.com/Soomrojb)
