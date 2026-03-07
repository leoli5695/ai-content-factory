# Web Scraping Demo - Universal Web Crawler

A lightweight, demonstration-only web scraping project with professional 3-engine fallback system.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Demo-orange.svg)

## Overview

This project demonstrates core web crawling capabilities with a **3-engine fallback mechanism**:
- **Engine A**: Standard HTTP requests
- **Engine B**: Advanced headers with fake user-agent
- **Engine C**: Playwright headless browser (JS rendering)

The crawler automatically degrades to the next engine when blocked, ensuring maximum success rate for demonstration purposes.

## Features (Demo Only)

- **Content Extraction**: Page title, meta description, raw text (scripts/styles stripped)
- **Link Parsing**: Extract valid links with intelligent filtering
- **Image Crawling**: Skip base64/empty resources, capture valid image URLs
- **E-commerce Support**: Product list scraping capabilities
- **Structured Output**: Clean JSON format with metadata
- **No Authentication**: Out-of-the-box usage, no login required
- **Western Professional UI**: Dark theme with syntax highlighting

## Demo Screenshots

### Main Interface
![Demo 1](demo_1.png)

### Crawling Results
![Demo 2](demo_2.png)

## Sample Output

See [www.amazon.com_20260307_140613.json](www.amazon.com_20260307_140613.json) for a complete crawling result example.

```json
{
  "url": "https://www.amazon.com/",
  "title": "Amazon.com. Spend less. Smile more.",
  "meta": {
    "description": "Free shipping on millions of items...",
    "keywords": "Amazon, Amazon.com, Books..."
  },
  "raw_text": "...",
  "links": [...],
  "images": [...],
  "crawler_tool": "playwright (chromium)",
  "task_id": "20260307-140421",
  "status": "success"
}
```

## Tech Stack

- **Python 3.8+**
- **CustomTkinter** - Modern dark UI framework
- **Playwright** - Browser automation for JS-rendered content
- **Requests** - HTTP client for static pages
- **BeautifulSoup4** - HTML parsing
- **Fake-UserAgent** - Random user-agent rotation

## Installation

```bash
# Clone the repository
git clone https://github.com/leoli5695/web-scraping-demo.git
cd web-scraping-demo

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

## Usage

```bash
# Run the GUI application
python scraper_gui.py
```

1. Enter a valid webpage URL in the input field
2. Click "Start Scraping" button
3. View real-time logs with 5-layer structure: `[INIT]` → `[TASK]` → `[ENGINE]` → `[PARSE]` → `[RESULT]`
4. Export results to JSON/Excel/Word/PDF

## Test URLs (Copy & Paste)

| URL | Purpose |
|-----|---------|
| `https://example.com` | Basic static page test |
| `https://httpbin.org/html` | Content extraction test |
| `https://www.scrapingcourse.com/ecommerce/` | E-commerce list test |
| `https://www.amazon.com/Best-Sellers-Electronics/zgbs/electronics` | Amazon best sellers test |

## Project Structure

```
web-scraping-demo/
├── scraper_gui.py          # Main GUI application
├── crawler.py              # Core crawling engine with 3-level fallback
├── exporter.py             # Data export (JSON/Excel/Word/PDF)
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── demo_1.png             # Screenshot 1
├── demo_2.png             # Screenshot 2
└── www.amazon.com_20260307_140613.json  # Sample output
```

## ⚠️ Critical Production-Grade Requirements (Demo Does NOT Include)

> **This is a demo project for learning and demonstration only.** It lacks enterprise-level anti-crawling mechanisms required for large commercial websites.

For production use on platforms like Amazon/Walmart/eBay, the following components are **MANDATORY** (not implemented in this demo):

### 1. Proxy/IP Rotation Pool
- Avoid IP blocking by rotating residential/datacenter proxies
- Support for proxy authentication and health checking

### 2. Cookie Pool & Session Management
- Maintain valid sessions across multiple accounts
- Automatic cookie refresh and rotation
- Avoid anti-bot detection through session diversity

### 3. Request Rate Limiting & Throttling
- Simulate human-like request frequency (random 1-5s delays)
- Exponential backoff on rate limit responses
- Distributed request scheduling

### 4. Human-Like Browser Behavior Simulation
- Random mouse movements and scroll actions
- Drag/scroll down to load dynamic content
- Random click intervals and page stay time (10-60s)
- Avoid mechanical, repetitive request patterns

### 5. CAPTCHA Solving Integration
- Support for reCAPTCHA v2/v3
- hCaptcha solving
- Amazon proprietary CAPTCHA handling

### 6. Browser Fingerprint Anti-Detection
- Spoof canvas fingerprinting
- WebGL noise injection
- Font fingerprint randomization
- Screen resolution diversity

### 7. Distributed Crawling Architecture
- Scale crawling tasks across multiple nodes
- Task queue management (Redis/RabbitMQ)
- Result aggregation and deduplication

This demo only shows **core crawling logic** (content extraction) without the above anti-crawling layers.

## Limitations

- **Demo Purpose Only**: Not suitable for production scraping at scale
- **No Proxy Support**: Direct connection only
- **Rate Limiting**: Basic delays only, no advanced throttling
- **CAPTCHA**: No automated CAPTCHA solving
- **Legal Compliance**: Users must comply with target website's robots.txt and ToS

## License

MIT License - See [LICENSE](LICENSE) for details.

## Author

**leoli5695** - [GitHub Profile](https://github.com/leoli5695)

---

> **Disclaimer**: This tool is for educational and demonstration purposes only. Users are responsible for complying with the terms of service of target websites and applicable laws. The author assumes no liability for misuse.
