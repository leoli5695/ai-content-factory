"""
Universal Pro Web Scraper GUI - Western Professional Aesthetic
Modern dark mode UI with syntax highlighting and smooth animations
"""

import customtkinter as ctk
from customtkinter import CTk, CTkFrame, CTkLabel, CTkEntry, CTkButton, CTkTextbox, CTkOptionMenu, CTkSwitch
import tkinter as tk
from tkinter import messagebox, filedialog
import json
import threading
import os
import sys
import re
import time

# Import local modules
from crawler import CrawlerEngine
from exporter import DataExporter


# Color Scheme - Western Tech Tool Style
COLORS = {
    'bg_primary': '#1E1E1E',
    'bg_secondary': '#2D2D2D',
    'bg_tertiary': '#1A1A1A',
    'border': '#383838',
    'border_hover': '#2563EB',
    'primary': '#2563EB',
    'primary_hover': '#1D4ED8',
    'secondary': '#64748B',
    'accent': '#0D9488',
    'error': '#EF4444',
    'warning': '#F59E0B',
    'text_primary': '#FFFFFF',
    'text_secondary': '#A1A1AA',
    'text_muted': '#71717A',
}


class ToastNotification:
    """
    Toast notification for success/error messages
    """
    def __init__(self, parent):
        self.parent = parent
        self.toast = None
        
    def show(self, message, msg_type='success', duration=3000):
        """
        Show toast notification
        """
        if self.toast:
            self.toast.destroy()
            
        self.toast = CTkFrame(
            self.parent,
            fg_color=COLORS['bg_secondary'],
            corner_radius=8,
            border_width=1,
            border_color=COLORS['border']
        )
        
        # Position at top right
        self.toast.place(relx=0.98, rely=0.02, anchor='ne')
        
        # Icon and color based on type
        if msg_type == 'success':
            icon = '✓'
            color = COLORS['accent']
        elif msg_type == 'error':
            icon = '✗'
            color = COLORS['error']
        else:
            icon = 'ℹ'
            color = COLORS['primary']
            
        label = CTkLabel(
            self.toast,
            text=f"{icon}  {message}",
            font=('Segoe UI', 12),
            text_color=color
        )
        label.pack(padx=16, pady=12)
        
        # Auto dismiss
        self.parent.after(duration, self.dismiss)
        
    def dismiss(self):
        """
        Dismiss toast notification
        """
        if self.toast:
            self.toast.destroy()
            self.toast = None


class UniversalProScraper(CTk):
    """
    Main application class - Western Professional Design
    """
    
    def __init__(self):
        super().__init__()
        
        # Initialize
        self.scraped_data = None
        self.exporter = DataExporter(log_callback=self._log_message)
        self.toast = ToastNotification(self)
        self.is_scraping = False
        
        # Setup UI
        self._setup_window()
        self._create_widgets()
        
        # Initial log - 5-layer professional logging [INIT] layer
        self._log_message("[INIT] Universal Pro Scraper v2.0 initialized")
        self._log_message("[INIT] 3-engine fallback system loaded: requests, requests+fake_useragent, playwright (chromium)")
        self._log_message("[INIT] Ready to accept tasks")
        
    def _setup_window(self):
        """
        Configure main window - Western Professional Style
        """
        self.title("Universal Pro Scraper")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Set dark mode theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        
        # Configure grid
        self.configure(fg_color=COLORS['bg_primary'])
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
    def _create_widgets(self):
        """
        Create all UI widgets - Western Professional Layout
        """
        # ========== HEADER ==========
        self.header = CTkFrame(
            self,
            fg_color=COLORS['bg_secondary'],
            corner_radius=0,
            height=60
        )
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_columnconfigure(0, weight=1)
        self.header.grid_propagate(False)
        
        # Logo/Title
        self.logo_label = CTkLabel(
            self.header,
            text="Universal Pro Scraper",
            font=('Segoe UI', 20, 'bold'),
            text_color=COLORS['text_primary']
        )
        self.logo_label.grid(row=0, column=0, padx=24, pady=16, sticky="w")
        
        # Version info
        self.version_label = CTkLabel(
            self.header,
            text="v2.0",
            font=('Segoe UI', 11),
            text_color=COLORS['text_muted']
        )
        self.version_label.grid(row=0, column=1, padx=(0, 24), pady=16, sticky="e")
        
        # ========== MAIN CONTENT ==========
        self.main_frame = CTkFrame(
            self,
            fg_color=COLORS['bg_primary'],
            corner_radius=0
        )
        self.main_frame.grid(row=1, column=0, padx=24, pady=16, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(3, weight=1)
        
        # ========== URL INPUT SECTION ==========
        self.url_section = CTkFrame(
            self.main_frame,
            fg_color='transparent'
        )
        self.url_section.grid(row=0, column=0, pady=(0, 16), sticky="ew")
        self.url_section.grid_columnconfigure(0, weight=1)
        
        # URL Label
        self.url_label = CTkLabel(
            self.url_section,
            text="Target URL",
            font=('Segoe UI', 14),
            text_color=COLORS['text_secondary']
        )
        self.url_label.grid(row=0, column=0, sticky="w", pady=(0, 8))
        
        # URL Input
        self.url_entry = CTkEntry(
            self.url_section,
            placeholder_text="https://example.com",
            height=48,
            font=('Segoe UI', 13),
            fg_color=COLORS['bg_secondary'],
            border_color=COLORS['border'],
            border_width=1,
            corner_radius=8,
            text_color=COLORS['text_primary']
        )
        self.url_entry.grid(row=1, column=0, sticky="ew")
        
        # ========== BUTTONS SECTION ==========
        self.buttons_section = CTkFrame(
            self.main_frame,
            fg_color='transparent'
        )
        self.buttons_section.grid(row=1, column=0, pady=(0, 16), sticky="w")
        
        # Start Scrape Button (Primary)
        self.scrape_button = CTkButton(
            self.buttons_section,
            text="Start Scrape",
            command=self._start_scrape,
            height=44,
            width=140,
            font=('Segoe UI', 14, 'bold'),
            fg_color=COLORS['primary'],
            hover_color=COLORS['primary_hover'],
            text_color='white',
            corner_radius=8
        )
        self.scrape_button.grid(row=0, column=0, padx=(0, 12))
        
        # Save JSON Button (Secondary)
        self.save_json_button = CTkButton(
            self.buttons_section,
            text="Save JSON",
            command=self._save_json,
            height=44,
            width=120,
            font=('Segoe UI', 14),
            fg_color=COLORS['bg_secondary'],
            hover_color=COLORS['border'],
            text_color=COLORS['text_primary'],
            border_color=COLORS['border'],
            border_width=1,
            corner_radius=8,
            state="disabled"
        )
        self.save_json_button.grid(row=0, column=1, padx=(0, 12))
        
        # Export Dropdown (Secondary)
        self.export_menu = CTkOptionMenu(
            self.buttons_section,
            values=["Export to Excel", "Export to Word", "Export to PDF"],
            command=self._handle_export,
            height=44,
            width=160,
            font=('Segoe UI', 14),
            fg_color=COLORS['bg_secondary'],
            button_color=COLORS['border'],
            button_hover_color=COLORS['border_hover'],
            text_color=COLORS['text_primary'],
            dropdown_fg_color=COLORS['bg_secondary'],
            dropdown_hover_color=COLORS['border'],
            dropdown_text_color=COLORS['text_primary'],
            corner_radius=8,
            state="disabled"
        )
        self.export_menu.grid(row=0, column=2)
        self.export_menu.set("Export File")
        
        # ========== STATUS CARD (Above the split section) ==========
        self.status_section = CTkFrame(
            self.main_frame,
            fg_color='transparent'
        )
        self.status_section.grid(row=2, column=0, pady=(0, 16), sticky="ew")
        
        self.status_card = CTkFrame(
            self.status_section,
            fg_color=COLORS['bg_secondary'],
            corner_radius=12
        )
        self.status_card.pack(fill='x')
        
        self.status_title = CTkLabel(
            self.status_card,
            text="Status",
            font=('Segoe UI', 16, 'bold'),
            text_color=COLORS['text_primary']
        )
        self.status_title.pack(anchor='w', padx=16, pady=(16, 8))
        
        self.status_content = CTkLabel(
            self.status_card,
            text="Ready",
            font=('Segoe UI', 14),
            text_color=COLORS['accent']
        )
        self.status_content.pack(anchor='w', padx=16, pady=(0, 16))
        
        # ========== LOGS & JSON SPLIT SECTION (Horizontal) ==========
        self.content_section = CTkFrame(
            self.main_frame,
            fg_color='transparent'
        )
        self.content_section.grid(row=3, column=0, pady=(0, 16), sticky="nsew")
        self.content_section.grid_columnconfigure(0, weight=1)
        self.content_section.grid_columnconfigure(1, weight=1)
        self.content_section.grid_rowconfigure(0, weight=1)
        
        # Log Window (Left - 50% width)
        self.log_card = CTkFrame(
            self.content_section,
            fg_color=COLORS['bg_secondary'],
            corner_radius=12
        )
        self.log_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")
        self.log_card.grid_columnconfigure(0, weight=1)
        self.log_card.grid_rowconfigure(1, weight=1)
        
        # Log Header
        self.log_header = CTkFrame(
            self.log_card,
            fg_color='transparent'
        )
        self.log_header.grid(row=0, column=0, padx=16, pady=(12, 8), sticky="ew")
        self.log_header.grid_columnconfigure(0, weight=1)
        
        self.log_title = CTkLabel(
            self.log_header,
            text="Logs",
            font=('Segoe UI', 14, 'bold'),
            text_color=COLORS['text_primary']
        )
        self.log_title.grid(row=0, column=0, sticky="w")
        
        self.clear_log_btn = CTkButton(
            self.log_header,
            text="Clear",
            command=self._clear_logs,
            height=28,
            width=60,
            font=('Segoe UI', 11),
            fg_color='transparent',
            hover_color=COLORS['border'],
            text_color=COLORS['text_secondary']
        )
        self.clear_log_btn.grid(row=0, column=1, sticky="e")
        
        # Log Text Area
        self.log_text = tk.Text(
            self.log_card,
            bg=COLORS['bg_tertiary'],
            fg=COLORS['text_secondary'],
            font=('Consolas', 12),
            relief='flat',
            padx=12,
            pady=12,
            wrap='word',
            state='disabled',
            highlightthickness=0,
            borderwidth=0
        )
        self.log_text.grid(row=1, column=0, padx=16, pady=(0, 16), sticky="nsew")
        
        # Log Scrollbar
        self.log_scrollbar = ctk.CTkScrollbar(
            self.log_card,
            command=self.log_text.yview,
            fg_color=COLORS['bg_tertiary'],
            button_color=COLORS['border'],
            button_hover_color=COLORS['secondary']
        )
        self.log_scrollbar.grid(row=1, column=1, padx=(0, 16), pady=(0, 16), sticky="ns")
        self.log_text.configure(yscrollcommand=self.log_scrollbar.set)
        
        # Configure log tags for 5-layer professional logging system
        # [INIT] Layer: System initialization - Light Blue
        self.log_text.tag_configure('init', foreground='#60A5FA', font=('Consolas', 12))
        # [TASK] Layer: Task lifecycle - Purple
        self.log_text.tag_configure('task', foreground='#A78BFA', font=('Consolas', 12))
        # [ENGINE] Layer: Request/Response - Cyan
        self.log_text.tag_configure('engine', foreground='#22D3EE', font=('Consolas', 12))
        # [PARSE] Layer: Data extraction - Green
        self.log_text.tag_configure('parse', foreground='#4ADE80', font=('Consolas', 12))
        # [RESULT] Layer: Final summary - Emerald Bold
        self.log_text.tag_configure('result', foreground='#10B981', font=('Consolas', 12, 'bold'))
        # [WARNING] Layer: Non-critical issues - Amber
        self.log_text.tag_configure('warning', foreground='#F59E0B', font=('Consolas', 12))
        # [ERROR] Layer: Failures - Red Bold
        self.log_text.tag_configure('error', foreground='#EF4444', font=('Consolas', 12, 'bold'))
        # [INFO] Legacy support - Teal
        self.log_text.tag_configure('info', foreground='#0D9488', font=('Consolas', 12))
        # URL highlighting - Blue
        self.log_text.tag_configure('url', foreground='#3B82F6', font=('Consolas', 12))
        # Number highlighting - Amber
        self.log_text.tag_configure('number', foreground='#F59E0B', font=('Consolas', 12))
        # Default text - Gray
        self.log_text.tag_configure('default', foreground='#A1A1AA', font=('Consolas', 12))
        
        # JSON Result Window (Right - 50% width)
        self.json_card = CTkFrame(
            self.content_section,
            fg_color=COLORS['bg_secondary'],
            corner_radius=12
        )
        self.json_card.grid(row=0, column=1, padx=(8, 0), sticky="nsew")
        self.json_card.grid_columnconfigure(0, weight=1)
        self.json_card.grid_rowconfigure(1, weight=1)
        
        # JSON Header
        self.json_header = CTkFrame(
            self.json_card,
            fg_color='transparent'
        )
        self.json_header.grid(row=0, column=0, padx=16, pady=(12, 8), sticky="ew")
        self.json_header.grid_columnconfigure(0, weight=1)
        
        self.json_title = CTkLabel(
            self.json_header,
            text="JSON Result",
            font=('Segoe UI', 14, 'bold'),
            text_color=COLORS['text_primary']
        )
        self.json_title.grid(row=0, column=0, sticky="w")
        
        self.copy_json_btn = CTkButton(
            self.json_header,
            text="Copy JSON",
            command=self._copy_json,
            height=28,
            width=90,
            font=('Segoe UI', 11),
            fg_color='transparent',
            hover_color=COLORS['border'],
            text_color=COLORS['text_secondary']
        )
        self.copy_json_btn.grid(row=0, column=1, sticky="e")
        
        # JSON Text Area
        self.json_text = tk.Text(
            self.json_card,
            bg=COLORS['bg_tertiary'],
            fg=COLORS['text_secondary'],
            font=('Consolas', 11),
            relief='flat',
            padx=16,
            pady=16,
            wrap='none',
            state='disabled',
            highlightthickness=0,
            borderwidth=0
        )
        self.json_text.grid(row=1, column=0, padx=16, pady=(0, 16), sticky="nsew")
        
        # JSON Scrollbar
        self.json_scrollbar_y = ctk.CTkScrollbar(
            self.json_card,
            command=self.json_text.yview,
            fg_color=COLORS['bg_tertiary'],
            button_color=COLORS['border'],
            button_hover_color=COLORS['secondary']
        )
        self.json_scrollbar_y.grid(row=1, column=1, padx=(0, 16), pady=(0, 16), sticky="ns")
        self.json_text.configure(yscrollcommand=self.json_scrollbar_y.set)
        
        # Configure JSON syntax highlighting tags
        self.json_text.tag_configure('key', foreground='#60A5FA')      # Blue for keys
        self.json_text.tag_configure('string', foreground='#4ADE80')   # Green for strings
        self.json_text.tag_configure('number', foreground='#FB923C')   # Orange for numbers
        self.json_text.tag_configure('boolean', foreground='#F472B6')  # Pink for boolean/null
        self.json_text.tag_configure('default', foreground='#A1A1AA')  # Gray for default
        
        # ========== FOOTER ==========
        self.footer = CTkFrame(
            self,
            fg_color=COLORS['bg_secondary'],
            corner_radius=0,
            height=40
        )
        self.footer.grid(row=2, column=0, sticky="ew")
        self.footer.grid_columnconfigure(0, weight=1)
        self.footer.grid_propagate(False)
        
        self.footer_left = CTkLabel(
            self.footer,
            text="© 2026 Universal Pro Scraper - For demo only",
            font=('Segoe UI', 10),
            text_color=COLORS['text_muted']
        )
        self.footer_left.grid(row=0, column=0, padx=24, pady=10, sticky="w")
        
        self.footer_right = CTkLabel(
            self.footer,
            text="Public pages only | Respect robots.txt",
            font=('Segoe UI', 10),
            text_color=COLORS['text_muted']
        )
        self.footer_right.grid(row=0, column=1, padx=24, pady=10, sticky="e")
        
    def _log_message(self, message: str):
        """
        Add message to log window with 5-layer professional logging system
        [INIT]=LightBlue, [TASK]=Purple, [ENGINE]=Cyan, [PARSE]=Green, [RESULT]=EmeraldBold
        [WARNING]=Amber, [ERROR]=RedBold, URLs=Blue, Numbers=Amber
        """
        import re
        
        self.log_text.configure(state='normal')
        
        # Determine tag based on 5-layer log structure
        if message.startswith('[INIT]'):
            level_tag = 'init'
        elif message.startswith('[TASK]'):
            level_tag = 'task'
        elif message.startswith('[ENGINE]'):
            level_tag = 'engine'
        elif message.startswith('[PARSE]'):
            level_tag = 'parse'
        elif message.startswith('[RESULT]'):
            level_tag = 'result'
        elif message.startswith('[ERROR]'):
            level_tag = 'error'
        elif message.startswith('[WARNING]'):
            level_tag = 'warning'
        elif message.startswith('[INFO]'):
            level_tag = 'info'
        else:
            level_tag = 'default'
        
        # Simple approach: color the layer tag, then insert rest with level color
        # URL and number highlighting applied via regex replacement
        if message.startswith('['):
            tag_end = message.find(']') + 1
            if tag_end > 0:
                level_part = message[:tag_end]
                rest = message[tag_end:]
                
                # Insert colored layer tag
                self.log_text.insert('end', level_part, level_tag)
                
                # Process rest: find URLs and numbers, insert with appropriate tags
                # Simple state machine approach
                i = 0
                current_text = ""
                
                while i < len(rest):
                    # Check for URL
                    url_match = re.match(r'https?://[^\s<>"{}|\\^`\[\]]+', rest[i:])
                    if url_match:
                        # Flush current text
                        if current_text:
                            # Check for numbers in current_text
                            self._insert_text_with_numbers(current_text, level_tag)
                            current_text = ""
                        # Insert URL
                        self.log_text.insert('end', url_match.group(), 'url')
                        i += len(url_match.group())
                        continue
                    
                    current_text += rest[i]
                    i += 1
                
                # Flush remaining text
                if current_text:
                    self._insert_text_with_numbers(current_text, level_tag)
            else:
                self.log_text.insert('end', message, level_tag)
        else:
            self.log_text.insert('end', message, level_tag)
        
        self.log_text.insert('end', '\n', level_tag)
        self.log_text.see('end')
        self.log_text.configure(state='disabled')
    
    def _insert_text_with_numbers(self, text: str, level_tag: str):
        """
        Insert text with number highlighting
        """
        import re
        # Find numbers (including decimals and units)
        number_pattern = r'\b\d+(?:\.\d+)?(?:\s*(?:seconds|s|ms|links|images|chars|meta|char))?\b'
        
        parts = re.split(f'({number_pattern})', text)
        for part in parts:
            if not part:
                continue
            if re.match(number_pattern, part) and any(c.isdigit() for c in part):
                self.log_text.insert('end', part, 'number')
            else:
                self.log_text.insert('end', part, level_tag)
        
    def _clear_logs(self):
        """
        Clear log window
        """
        self.log_text.configure(state='normal')
        self.log_text.delete('1.0', 'end')
        self.log_text.configure(state='disabled')
        self._log_message("[INFO] Logs cleared")
        
    def _highlight_json(self, json_str: str):
        """
        Apply syntax highlighting to JSON
        """
        self.json_text.configure(state='normal')
        self.json_text.delete('1.0', 'end')
        
        # Simple JSON syntax highlighting
        lines = json_str.split('\n')
        for line in lines:
            # Highlight keys (text before colon in quotes)
            parts = re.split(r'(".*?")', line)
            is_key = True
            for part in parts:
                if part.startswith('"') and part.endswith('"'):
                    if is_key and ':' in line and line.index(part) < line.index(':'):
                        self.json_text.insert('end', part, 'key')
                    else:
                        self.json_text.insert('end', part, 'string')
                    is_key = False
                elif part.strip() in ['true', 'false', 'null']:
                    self.json_text.insert('end', part, 'boolean')
                elif re.match(r'^-?\d+\.?\d*$', part.strip()):
                    self.json_text.insert('end', part, 'number')
                else:
                    self.json_text.insert('end', part, 'default')
            self.json_text.insert('end', '\n')
            
        self.json_text.configure(state='disabled')
        
    def _update_status(self, status: str, status_type: str = 'ready'):
        """
        Update status card
        """
        self.status_content.configure(text=status)
        
        if status_type == 'ready':
            color = COLORS['accent']
        elif status_type == 'crawling':
            color = COLORS['warning']
        elif status_type == 'success':
            color = COLORS['accent']
        elif status_type == 'error':
            color = COLORS['error']
        else:
            color = COLORS['text_secondary']
            
        self.status_content.configure(text_color=color)
        
    def _start_scrape(self):
        """
        Start the scraping process
        """
        url = self.url_entry.get().strip()
        
        if not url:
            self.toast.show("Please enter a URL", "error")
            return
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            self.url_entry.delete(0, "end")
            self.url_entry.insert(0, url)
            
        self._update_status("Crawling...", "crawling")
        self.is_scraping = True
        
        # Update button to show loading
        self.scrape_button.configure(
            text="Scraping...",
            state="disabled"
        )
        
        # Disable other buttons
        self.save_json_button.configure(state="disabled")
        self.export_menu.configure(state="disabled")
        
        # Start scraping in thread
        thread = threading.Thread(target=self._scrape_thread, args=(url,))
        thread.daemon = True
        thread.start()
        
    def _scrape_thread(self, url: str):
        """
        Scraping thread function
        """
        try:
            crawler = CrawlerEngine(log_callback=self._log_message)
            success, data = crawler.crawl(url)
            
            if success:
                self.scraped_data = data
                self.after(0, self._scrape_success, data)
            else:
                self.after(0, self._scrape_failed)
                
        except Exception as e:
            self._log_message(f"[ERROR] Scraping error: {str(e)}")
            self.after(0, self._scrape_failed)
            
    def _scrape_success(self, data: dict):
        """
        Handle successful scrape
        """
        self._update_status("Success", "success")
        self.is_scraping = False
        
        # Restore button
        self.scrape_button.configure(
            text="Start Scrape",
            state="normal"
        )
        
        # Enable buttons
        self.save_json_button.configure(state="normal")
        self.export_menu.configure(state="normal")
        
        # Display JSON with highlighting
        json_str = json.dumps(data, indent=2, ensure_ascii=False)
        self._highlight_json(json_str)
        
        # [RESULT] layer logging already handled by crawler, just add GUI-specific summary
        crawler_tool = data.get('crawler_tool', 'unknown')
        self._log_message(f"[PARSE] JSON formatted and displayed")
        self._log_message(f"[RESULT] GUI ready for export | Crawler tool used: {crawler_tool}")
        
        self.toast.show("Scraping completed successfully", "success")
        
    def _scrape_failed(self):
        """
        Handle failed scrape
        """
        self._update_status("Failed", "error")
        self.is_scraping = False
        
        # Restore button
        self.scrape_button.configure(
            text="Start Scrape",
            state="normal"
        )
        
        self.toast.show("Scraping failed", "error")
        
    def _generate_filename(self, extension: str) -> str:
        """
        Generate default filename based on URL and timestamp
        """
        from datetime import datetime
        import re
        
        url = self.scraped_data.get('url', 'scraped')
        # Extract domain from URL
        domain = re.sub(r'https?://', '', url)
        domain = re.sub(r'/.*$', '', domain)
        domain = re.sub(r'[^a-zA-Z0-9.-]', '_', domain)
        
        # Add timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        return f"{domain}_{timestamp}.{extension}"
        
    def _save_json(self):
        """
        Save scraped data to JSON file
        """
        if not self.scraped_data:
            self.toast.show("No data to save", "error")
            return
            
        default_filename = self._generate_filename('json')
        
        filepath = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Save JSON File",
            initialfile=default_filename
        )
        
        if filepath:
            if self.exporter.export_json(self.scraped_data, filepath):
                self.toast.show(f"JSON saved successfully", "success")
            else:
                self.toast.show("Failed to save JSON", "error")
                
    def _copy_json(self):
        """
        Copy JSON to clipboard
        """
        if not self.scraped_data:
            self.toast.show("No data to copy", "error")
            return
            
        json_str = json.dumps(self.scraped_data, indent=2, ensure_ascii=False)
        self.clipboard_clear()
        self.clipboard_append(json_str)
        self.toast.show("JSON copied to clipboard", "success")
        
    def _handle_export(self, choice: str):
        """
        Handle export menu selection
        """
        if not self.scraped_data:
            self.toast.show("No data to export", "error")
            self.export_menu.set("Export File")
            return
            
        export_map = {
            "Export to Excel": (".xlsx", "Excel files", self.exporter.export_excel),
            "Export to Word": (".docx", "Word files", self.exporter.export_word),
            "Export to PDF": (".pdf", "PDF files", self.exporter.export_pdf)
        }
        
        if choice in export_map:
            ext, filetype, export_func = export_map[choice]
            default_filename = self._generate_filename(ext.replace('.', ''))
            
            filepath = filedialog.asksaveasfilename(
                defaultextension=ext,
                filetypes=[(filetype, f"*{ext}"), ("All files", "*.*")],
                title=f"Save {choice.replace('Export to ', '')} File",
                initialfile=default_filename
            )
            
            if filepath:
                if export_func(self.scraped_data, filepath):
                    self.toast.show(f"Exported successfully", "success")
                else:
                    self.toast.show("Export failed", "error")
                    
        self.export_menu.set("Export File")


def main():
    """
    Main entry point
    """
    app = UniversalProScraper()
    app.mainloop()


if __name__ == "__main__":
    main()
