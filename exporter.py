"""
Exporter Module for Universal Pro Web Scraper
Handles export to JSON, Excel, Word, and PDF formats
"""

import json
import os
from datetime import datetime
from typing import Dict, List


class DataExporter:
    """
    Handles exporting scraped data to various formats
    """
    
    def __init__(self, log_callback=None):
        self.log_callback = log_callback
        
    def log(self, message: str):
        """
        Log message to callback if available
        """
        if self.log_callback:
            self.log_callback(message)
        print(message)
        
    def export_json(self, data: Dict, filepath: str) -> bool:
        """
        Export data to JSON file
        """
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            self.log(f"[INFO] JSON exported to: {filepath}")
            return True
        except Exception as e:
            self.log(f"[ERROR] JSON export failed: {str(e)}")
            return False
            
    def export_excel(self, data: Dict, filepath: str) -> bool:
        """
        Export data to Excel (.xlsx) file with proper table structure
        """
        try:
            import pandas as pd
            
            # Create main summary sheet
            summary_data = {
                'Field': [],
                'Value': []
            }
            
            # Core fields
            summary_data['Field'].append('Task ID')
            summary_data['Value'].append(data.get('task_id', ''))
            
            summary_data['Field'].append('Status')
            summary_data['Value'].append(data.get('status', ''))
            
            summary_data['Field'].append('URL')
            summary_data['Value'].append(data.get('url', ''))
            
            summary_data['Field'].append('Title')
            summary_data['Value'].append(data.get('title', ''))
            
            summary_data['Field'].append('Engine Used')
            summary_data['Value'].append(data.get('engine_used', ''))
            
            summary_data['Field'].append('Meta Tags Count')
            summary_data['Value'].append(len(data.get('meta', {})))
            
            summary_data['Field'].append('Links Count')
            summary_data['Value'].append(len(data.get('links', [])))
            
            summary_data['Field'].append('Images Count')
            summary_data['Value'].append(len(data.get('images', [])))
            
            summary_data['Field'].append('Raw Text Length')
            summary_data['Value'].append(len(data.get('raw_text', '')))
            
            # Meta data
            meta = data.get('meta', {})
            for key, value in list(meta.items())[:20]:  # Limit to 20 meta tags
                summary_data['Field'].append(f'Meta: {key}')
                summary_data['Value'].append(str(value)[:500])
            
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                # Summary sheet
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
                
                # Links sheet
                links = data.get('links', [])
                if links:
                    links_df = pd.DataFrame(links)
                    links_df.to_excel(writer, sheet_name='Links', index=False)
                
                # Images sheet
                images = data.get('images', [])
                if images:
                    images_df = pd.DataFrame(images)
                    images_df.to_excel(writer, sheet_name='Images', index=False)
                
            self.log(f"[INFO] Excel exported to: {filepath}")
            return True
            
        except Exception as e:
            self.log(f"[ERROR] Excel export failed: {str(e)}")
            return False
            
    def export_word(self, data: Dict, filepath: str) -> bool:
        """
        Export data to Word (.docx) file
        """
        try:
            from docx import Document
            from docx.shared import Pt, Inches
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            
            doc = Document()
            
            # Title
            title = doc.add_heading('Universal Pro Web Scraper Report', 0)
            title.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # Timestamp
            doc.add_paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            doc.add_paragraph()
            
            # Task Info
            doc.add_heading('Task Information', level=1)
            p = doc.add_paragraph()
            p.add_run(f"Task ID: ").bold = True
            p.add_run(data.get('task_id', 'N/A'))
            p = doc.add_paragraph()
            p.add_run(f"Status: ").bold = True
            p.add_run(data.get('status', 'N/A'))
            p = doc.add_paragraph()
            p.add_run(f"Engine Used: ").bold = True
            p.add_run(data.get('engine_used', 'N/A'))
            
            # URL
            doc.add_heading('Source URL', level=1)
            doc.add_paragraph(data.get('url', 'N/A'))
            
            # Title
            doc.add_heading('Page Title', level=1)
            doc.add_paragraph(data.get('title', 'N/A'))
            
            # Summary
            doc.add_heading('Summary', level=1)
            meta_count = len(data.get('meta', {}))
            links_count = len(data.get('links', []))
            images_count = len(data.get('images', []))
            text_length = len(data.get('raw_text', ''))
            doc.add_paragraph(f"Meta tags: {meta_count}")
            doc.add_paragraph(f"Links: {links_count}")
            doc.add_paragraph(f"Images: {images_count}")
            doc.add_paragraph(f"Raw text length: {text_length} characters")
            
            # Meta Data
            doc.add_heading('Meta Data', level=1)
            meta = data.get('meta', {})
            if meta:
                for key, value in list(meta.items())[:20]:  # Limit to 20
                    p = doc.add_paragraph()
                    p.add_run(f"{key}: ").bold = True
                    p.add_run(str(value))
            else:
                doc.add_paragraph('No meta data found')
                
            # Raw Text Content
            doc.add_heading('Page Content', level=1)
            raw_text = data.get('raw_text', '')
            if raw_text:
                # Split into paragraphs for better readability
                paragraphs = raw_text.split('\n')
                for para in paragraphs[:100]:  # Limit paragraphs
                    if para.strip():
                        doc.add_paragraph(para.strip())
            else:
                doc.add_paragraph('No text content found')
                
            # Links
            doc.add_heading('Links Found', level=1)
            links = data.get('links', [])
            doc.add_paragraph(f"Total links: {len(links)}")
            if links:
                for i, link in enumerate(links[:30], 1):  # Limit to 30 links
                    p = doc.add_paragraph(style='List Number')
                    p.add_run(f"{link.get('text', 'No text')}\n").bold = True
                    p.add_run(link.get('href', 'No URL'))
                    
            # Images
            doc.add_heading('Images Found', level=1)
            images = data.get('images', [])
            doc.add_paragraph(f"Total images: {len(images)}")
            if images:
                for i, img in enumerate(images[:20], 1):  # Limit to 20 images
                    p = doc.add_paragraph(style='List Number')
                    p.add_run(f"Alt: {img.get('alt', 'No alt text')}\n")
                    p.add_run(img.get('src', 'No URL'))
                    
            doc.save(filepath)
            self.log(f"[INFO] Word document exported to: {filepath}")
            return True
            
        except Exception as e:
            self.log(f"[ERROR] Word export failed: {str(e)}")
            return False
            
    def export_pdf(self, data: Dict, filepath: str) -> bool:
        """
        Export data to PDF file
        """
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
            from reportlab.lib import colors
            from reportlab.lib.enums import TA_CENTER, TA_LEFT
            
            doc = SimpleDocTemplate(
                filepath,
                pagesize=letter,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=18
            )
            
            styles = getSampleStyleSheet()
            story = []
            
            # Title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=20,
                textColor=colors.HexColor('#1a1a1a'),
                alignment=TA_CENTER,
                spaceAfter=20
            )
            story.append(Paragraph("Universal Pro Web Scraper Report", title_style))
            story.append(Spacer(1, 0.1*inch))
            
            # Timestamp
            story.append(Paragraph(
                f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                styles['Normal']
            ))
            story.append(Spacer(1, 0.2*inch))
            
            # URL
            story.append(Paragraph("<b>Source URL:</b>", styles['Heading2']))
            story.append(Paragraph(data.get('url', 'N/A'), styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
            
            # Title
            story.append(Paragraph("<b>Page Title:</b>", styles['Heading2']))
            story.append(Paragraph(data.get('title', 'N/A'), styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
            
            # Engine
            story.append(Paragraph("<b>Crawling Engine:</b>", styles['Heading2']))
            engine = data.get('engine_used', 'N/A')
            story.append(Paragraph(f"Engine {engine} was used successfully", styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
            
            # Meta Data
            story.append(Paragraph("<b>Meta Data:</b>", styles['Heading2']))
            meta = data.get('meta', {})
            if meta:
                meta_table = []
                meta_table.append(['Property', 'Value'])
                for key, value in list(meta.items())[:10]:
                    meta_table.append([
                        str(key)[:30],
                        str(value)[:50]
                    ])
                
                table = Table(meta_table, colWidths=[2*inch, 4*inch])
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(table)
            else:
                story.append(Paragraph('No meta data found', styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
            
            # Text Content
            story.append(Paragraph("<b>Page Content Preview:</b>", styles['Heading2']))
            all_text = data.get('all_text', '')
            if all_text:
                # Truncate and clean text for PDF
                text_preview = all_text[:2000].replace('\n', ' ').replace('\r', '')
                story.append(Paragraph(text_preview, styles['Normal']))
            else:
                story.append(Paragraph('No text content found', styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
            
            # Links and Images count
            story.append(Paragraph("<b>Summary:</b>", styles['Heading2']))
            links_count = len(data.get('links', []))
            images_count = len(data.get('images', []))
            story.append(Paragraph(f"Total links found: {links_count}", styles['Normal']))
            story.append(Paragraph(f"Total images found: {images_count}", styles['Normal']))
            
            doc.build(story)
            self.log(f"[INFO] PDF exported to: {filepath}")
            return True
            
        except Exception as e:
            self.log(f"[ERROR] PDF export failed: {str(e)}")
            return False
