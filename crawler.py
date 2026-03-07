"""
Crawler Module for Universal Pro Web Scraper v2.1
Implements 3-level crawling engine with auto fallback
Professional structured logging with data cleaning
"""

import time
import requests
import re
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from typing import Dict, List, Optional, Tuple
from urllib.parse import urljoin, urlparse
from datetime import datetime


class CrawlerEngine:
    """
    Main crawler class with 3-level engine fallback
    Professional 5-layer logging: INIT -> TASK -> ENGINE -> PARSE -> RESULT
    """
    
    def __init__(self, log_callback=None):
        self.log_callback = log_callback
        self.ua = UserAgent()
        self.result_data = {}
        self.task_id = None
        self.task_start_time = None
        
    def log(self, message: str):
        """
        Log message to callback if available
        """
        if self.log_callback:
            self.log_callback(message)
        print(message)
        
    def _generate_task_id(self) -> str:
        """
        Generate unique task ID: YYYYMMDD-HHMMSS
        """
        return datetime.now().strftime('%Y%m%d-%H%M%S')
        
    def crawl(self, url: str) -> Tuple[bool, Dict]:
        """
        Main crawl method with 3-level fallback
        Returns: (success: bool, data: dict)
        """
        # [INIT] Layer: Task initialization
        self.task_id = self._generate_task_id()
        self.task_start_time = time.time()
        
        self.log(f"[TASK] Task #{self.task_id} started | URL: {url} | Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # [ENGINE] Layer: Engine A (requests)
        self.log(f"[ENGINE] Attempting crawler tool: requests")
        success, data = self._engine_a_requests(url)
        if success:
            elapsed = time.time() - self.task_start_time
            data["task_id"] = self.task_id
            data["status"] = "success"
            data["crawler_tool"] = "requests"
            self._log_result(data, elapsed)
            return True, data
        
        # [ENGINE] Layer: Fallback to Engine B (requests+fake_useragent)
        self.log(f"[ERROR] requests failed: {data.get('error', 'Unknown error')}")
        self.log(f"[WARNING] Falling back to: requests+fake_useragent")
        success, data = self._engine_b_advanced(url)
        if success:
            elapsed = time.time() - self.task_start_time
            data["task_id"] = self.task_id
            data["status"] = "success"
            data["crawler_tool"] = "requests+fake_useragent"
            self._log_result(data, elapsed)
            return True, data
            
        # [ENGINE] Layer: Fallback to Engine C (playwright)
        self.log(f"[ERROR] requests+fake_useragent failed: {data.get('error', 'Unknown error')}")
        self.log(f"[WARNING] Falling back to: playwright (chromium)")
        success, data = self._engine_c_playwright(url)
        if success:
            elapsed = time.time() - self.task_start_time
            data["task_id"] = self.task_id
            data["status"] = "success"
            data["crawler_tool"] = "playwright (chromium)"
            self._log_result(data, elapsed)
            return True, data
            
        # [RESULT] Layer: All tools failed
        elapsed = time.time() - self.task_start_time
        self.log(f"[ERROR] All crawling tools failed after {elapsed:.1f}s")
        self.log(f"[RESULT] Task #{self.task_id} failed | Crawler tool: all_tools_failed | Total: {elapsed:.1f}s")
        
        # Return failed status with empty data structure
        failed_data = {
            "task_id": self.task_id,
            "status": "failed",
            "url": url,
            "title": "",
            "meta": {},
            "raw_text": "",
            "links": [],
            "images": [],
            "crawler_tool": "all_tools_failed"
        }
        return False, failed_data
        
    def _log_result(self, data: Dict, elapsed: float):
        """
        Log final result summary
        """
        crawler_tool = data.get('crawler_tool', 'requests')
        links_count = len(data.get('links', []))
        images_count = len(data.get('images', []))
        meta_count = len(data.get('meta', {}))
        text_length = len(data.get('raw_text', ''))
        
        self.log(f"[RESULT] Task #{self.task_id} completed | Crawler tool: {crawler_tool} | Total: {elapsed:.1f}s")
        self.log(f"[RESULT] Data: {meta_count} meta, {links_count} links, {images_count} images, {text_length} chars")
        
    def _is_content_empty(self, data: Dict) -> bool:
        """
        Check if crawled content is effectively empty/blocked
        Returns True if content is empty or anti-crawl page
        """
        title = data.get('title', '').strip()
        raw_text = data.get('raw_text', '').strip()
        links = data.get('links', [])
        
        # Check if title is empty or generic anti-crawl message
        if not title or title.lower() in ['', 'access denied', '403 forbidden', 'blocked']:
            # Also check raw_text
            if len(raw_text) < 100 and len(links) < 3:
                return True
        
        # Check if raw_text is too short (likely blocked)
        if len(raw_text) < 50 and len(links) < 2:
            return True
            
        return False
        
    def _is_valid_link_text(self, text: str) -> bool:
        """
        Check if link text is valid (not empty, not just symbols)
        """
        if not text:
            return False
        # Remove whitespace and check
        cleaned = text.strip()
        if not cleaned:
            return False
        # Check if it's only symbols (allow alphanumeric + some punctuation)
        if re.match(r'^[\s\W_]+$', cleaned):
            return False
        return True
        
    def _is_valid_image_src(self, src: str) -> bool:
        """
        Check if image src is valid (not base64, not empty, not placeholder)
        """
        if not src:
            return False
        # Filter out base64 images
        if src.startswith('data:'):
            return False
        # Filter out common placeholder patterns
        if 'placeholder' in src.lower() or 'spacer' in src.lower():
            return False
        return True
        
    def _engine_a_requests(self, url: str) -> Tuple[bool, Dict]:
        """
        Engine A: Basic Requests with simple headers
        """
        try:
            headers = {'User-Agent': self.ua.random}
            
            self.log(f"[ENGINE] UA: {headers['User-Agent'][:70]}...")
            
            start_time = time.time()
            response = requests.get(url, headers=headers, timeout=12)
            elapsed = time.time() - start_time
            
            self.log(f"[ENGINE] GET {url} | Status: {response.status_code} | Time: {elapsed:.1f}s")
            
            # Check for problematic status codes
            if response.status_code in [202, 204, 301, 302, 429, 503]:
                self.log(f"[WARNING] requests: Status {response.status_code} - possible blocking/redirect")
                return False, {"error": f"Status {response.status_code} - possible blocking"}
            
            response.raise_for_status()
            
            # Parse and validate content
            success, data = self._parse_html(url, response.text)
            
            # Check if content is actually empty/blocked
            if success and self._is_content_empty(data):
                self.log(f"[WARNING] requests: Content empty or blocked (anti-crawl detected)")
                return False, {"error": "Empty content - anti-crawl detected"}
            
            return success, data
            
        except requests.exceptions.HTTPError as e:
            error_msg = f"{e.response.status_code} {e.response.reason}"
            self.log(f"[ERROR] Engine A failed: {error_msg}")
            return False, {"error": error_msg}
        except requests.exceptions.Timeout:
            self.log(f"[ERROR] Engine A failed: Timeout (12s)")
            return False, {"error": "Timeout"}
        except Exception as e:
            self.log(f"[ERROR] Engine A error: {str(e)}")
            return False, {"error": str(e)}
            
    def _engine_b_advanced(self, url: str) -> Tuple[bool, Dict]:
        """
        Engine B: Advanced browser headers simulation
        """
        try:
            parsed_url = urlparse(url)
            referer = f"{parsed_url.scheme}://{parsed_url.netloc}"
            
            headers = {
                'User-Agent': self.ua.random,
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
                'Sec-Fetch-User': '?1',
                'Cache-Control': 'max-age=0',
                'Referer': referer
            }
            
            self.log(f"[ENGINE] Using advanced headers with referer: {referer}")
            
            start_time = time.time()
            response = requests.get(url, headers=headers, timeout=15)
            elapsed = time.time() - start_time
            
            self.log(f"[ENGINE] GET {url} | Status: {response.status_code} | Time: {elapsed:.1f}s")
            
            # Check for problematic status codes
            if response.status_code in [202, 204, 301, 302, 429, 503]:
                self.log(f"[WARNING] requests+fake_useragent: Status {response.status_code} - possible blocking/redirect")
                return False, {"error": f"Status {response.status_code} - possible blocking"}
            
            response.raise_for_status()
            
            # Parse and validate content
            success, data = self._parse_html(url, response.text)
            
            # Check if content is actually empty/blocked
            if success and self._is_content_empty(data):
                self.log(f"[WARNING] requests+fake_useragent: Content empty or blocked (anti-crawl detected)")
                return False, {"error": "Empty content - anti-crawl detected"}
            
            return success, data
            
        except requests.exceptions.HTTPError as e:
            error_msg = f"{e.response.status_code} {e.response.reason}"
            self.log(f"[ERROR] Engine B failed: {error_msg}")
            return False, {"error": error_msg}
        except requests.exceptions.Timeout:
            self.log(f"[ERROR] Engine B failed: Timeout (15s)")
            return False, {"error": "Timeout"}
        except Exception as e:
            self.log(f"[ERROR] Engine B error: {str(e)}")
            return False, {"error": str(e)}
            
    def _engine_c_playwright(self, url: str) -> Tuple[bool, Dict]:
        """
        Engine C: Playwright headless browser with JS rendering
        """
        try:
            from playwright.sync_api import sync_playwright
            
            self.log(f"[ENGINE] playwright (chromium) initialized | Page loading...")
            
            with sync_playwright() as p:
                browser = p.chromium.launch(
                    headless=True,
                    args=['--disable-images']
                )
                
                context = browser.new_context(
                    user_agent=self.ua.random,
                    viewport={'width': 1920, 'height': 1080}
                )
                
                page = context.new_page()
                
                # Disable image loading for speed
                page.route("**/*.{png,jpg,jpeg,gif,svg,webp}", lambda route: route.abort())
                
                start_time = time.time()
                page.goto(url, wait_until='networkidle', timeout=30000)
                elapsed = time.time() - start_time
                
                self.log(f"[ENGINE] Page loaded in {elapsed:.1f}s | Extracting rendered content")
                
                # Wait for dynamic content
                time.sleep(2)
                
                html_content = page.content()
                
                browser.close()
                
                self.log(f"[ENGINE] JS-rendered content detected | Parsing dynamic DOM")
                
                return self._parse_html(url, html_content)
                
        except Exception as e:
            self.log(f"[ERROR] Engine C error: {str(e)}")
            return False, {"error": str(e)}
            
    def _parse_html(self, url: str, html: str) -> Tuple[bool, Dict]:
        """
        Parse HTML content and extract universal data with cleaning
        """
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            # [PARSE] Extract title
            title = ""
            title_tag = soup.find('title')
            if title_tag:
                title = title_tag.get_text(strip=True)
                self.log(f"[PARSE] Title extracted: \"{title[:70]}{'...' if len(title) > 70 else ''}\"")
                
            # [PARSE] Extract meta tags
            meta_data = {}
            for meta in soup.find_all('meta'):
                name = meta.get('name', meta.get('property', ''))
                content = meta.get('content', '')
                if name and content:
                    meta_data[name] = content
            
            self.log(f"[PARSE] Meta tags: {len(meta_data)} extracted")
            
            # [PARSE] Extract clean text (remove script/style/nav/footer/header)
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            body = soup.find('body')
            if body:
                raw_text = body.get_text(separator='\n', strip=True)
                lines = [line.strip() for line in raw_text.split('\n') if line.strip()]
                raw_text = '\n'.join(lines)
            else:
                raw_text = soup.get_text(separator='\n', strip=True)
            
            raw_text = raw_text[:10000]
            self.log(f"[PARSE] Raw text: {len(raw_text)} chars (scripts stripped)")
            
            # [PARSE] Extract and clean links
            links = []
            invalid_links = 0
            for link in soup.find_all('a', href=True):
                href = link.get('href', '')
                text = link.get_text(strip=True)
                
                # Skip invalid hrefs
                if not href or href.startswith(('#', 'javascript:', 'mailto:', 'tel:')):
                    invalid_links += 1
                    continue
                
                # Skip invalid text
                if not self._is_valid_link_text(text):
                    invalid_links += 1
                    continue
                
                absolute_url = urljoin(url, href)
                links.append({
                    'href': absolute_url,
                    'text': text[:200]
                })
                    
            self.log(f"[PARSE] Links: {len(links)} valid ({invalid_links} invalid filtered)")
            
            # [PARSE] Extract and clean images
            images = []
            invalid_images = 0
            for img in soup.find_all('img', src=True):
                src = img.get('src', '')
                alt = img.get('alt', '')
                
                # Skip invalid src
                if not self._is_valid_image_src(src):
                    invalid_images += 1
                    continue
                
                absolute_url = urljoin(url, src)
                images.append({
                    'src': absolute_url,
                    'alt': alt[:200]
                })
                    
            self.log(f"[PARSE] Images: {len(images)} valid ({invalid_images} base64/empty filtered)")
            
            # Build UNIVERSAL response data
            data = {
                'url': url,
                'title': title,
                'meta': meta_data,
                'raw_text': raw_text,
                'links': links[:100],
                'images': images[:50],
                'engine_used': ''
            }
            
            return True, data
            
        except Exception as e:
            self.log(f"[ERROR] Parse error: {str(e)}")
            return False, {"error": f"Parse failed: {str(e)}"}
