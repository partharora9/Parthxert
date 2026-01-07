from fpdf import FPDF
import os
from datetime import datetime

class ManualPDF(FPDF):
    def header(self):
        if self.page_no() == 1: return
        self.set_font('Arial', 'B', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, 'CyberHunter Suite v2.0 - Technical Documentation', 0, 0, 'L')
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, num, label):
        self.set_font('Arial', 'B', 16)
        self.set_text_color(0, 0, 0)
        self.cell(0, 10, f"{num}. {label}", 0, 1, 'L')
        self.ln(4)
        self.set_draw_color(0, 255, 157) # Green line
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(8)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 6, body)
        self.ln()

    def add_module_item(self, name, desc):
        self.set_font('Arial', 'B', 11)
        self.set_text_color(0, 0, 0)
        # Sanitize name
        name = name.encode('latin-1', 'replace').decode('latin-1')
        self.cell(50, 8, f"- {name}", 0, 0)
        
        self.set_font('Arial', '', 11)
        self.set_text_color(60, 60, 60)
        # Sanitize desc
        desc = desc.encode('latin-1', 'replace').decode('latin-1')
        self.multi_cell(0, 8, desc)

def generate_manual():
    pdf = ManualPDF()
    pdf.alias_nb_pages()
    
    # --- COVER PAGE ---
    pdf.add_page()
    pdf.set_fill_color(10, 10, 15)
    pdf.rect(0, 0, 210, 297, 'F')
    
    pdf.set_y(100)
    pdf.set_font('Arial', 'B', 36)
    pdf.set_text_color(0, 255, 157) # Neon Green
    pdf.cell(0, 20, "CYBER HUNTER", 0, 1, 'C')
    pdf.set_font('Arial', 'B', 24)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 15, "AUTOMATED PENTEST SUITE", 0, 1, 'C')
    
    pdf.set_y(250)
    pdf.set_font('Courier', '', 12)
    pdf.set_text_color(150, 150, 150)
    pdf.cell(0, 10, "OFFICIAL TECHNICAL DOCUMENTATION", 0, 1, 'C')
    pdf.cell(0, 10, f"Generated: {datetime.now().strftime('%Y-%m-%d')}", 0, 1, 'C')
    
    # --- CONTENT ---
    pdf.add_page()
    
    # 1. Introduction
    pdf.chapter_title(1, "Introduction")
    pdf.chapter_body(
        "CyberHunter is an advanced, automated penetration testing and reconnaissance framework designed "
        "for security researchers and ethical hackers. It aggregates over 35 distinct analysis modules "
        "into a single, unified dashboard, providing real-time intelligence on web applications."
    )
    
    # 2. Key Features
    pdf.chapter_title(2, "Core Capabilities")
    pdf.chapter_body(
        "The suite is built on a modular Python architecture using FastAPI for high-performance "
        "asynchronous scanning. Key features include:\n"
        "- Real-time Terminal Feedback System\n"
        "- PDF Reporting Engine with Risk Analysis\n"
        "- Responsive Cyberpunk UI with Live Telemetry\n"
        "- Heuristic Vulnerability Detection\n"
    )

    # 3. Module Dictionary
    pdf.chapter_title(3, "Module Dictionary (35+ Scans)")
    
    modules = [
        ("WP Users", "Enumerates WordPress user IDs via REST API and author archives."),
        ("WP Plugins", "Detects installed plugins and checks for known vulnerabilities."),
        ("SQL Injection", "Heuristic testing of GET/POST parameters for SQL errors."),
        ("XSS Scanner", "Tests for Reflected Cross-Site Scripting vulnerabilities."),
        ("Port Scan", "Scans common service ports (21, 22, 80, 443, 3306, etc.)."),
        ("Subdomains", "Queries crt.sh transparency logs for subdomain enumeration."),
        ("Tech Stack", "Deep analysis of headers and HTML to detect CMS & Frameworks."),
        ("WHOIS", "Retrieves domain registration, registrar, and expiry info."),
        ("SSL Cert", "Validates certificate chain, issuer, and expiration dates."),
        ("Robots.txt", "Analyzes crawl rules to likely admin paths."),
        ("Sensitive Files", "Fuzzes for common leaks (.env, .git, backup.sql)."),
        ("WAF Detect", "Identifies War, Cloudflare, and generic firewalls."),
        ("DNS Records", "Extracts A, MX, NS, and TXT records."),
        ("Headers", "Audits missing security headers (CSP, HSTS, X-Frame)."),
        ("Phishing Check", "Heuristic analysis of domain similarity and reputation."),
        # Add a few summary lines for brevity
        ("...and 20 others", "Includes CORS, Cookies, API Fuzzing, Load Testing, etc.")
    ]
    
    for name, desc in modules:
        pdf.add_module_item(name, desc)
    
    pdf.ln(5)
    
    # 4. Legal
    pdf.chapter_title(4, "Legal Disclaimer")
    pdf.chapter_body(
        "This tool is for EDUCATIONAL and ETHICAL TESTING purposes only. "
        "Usage against targets without prior mutual consent is illegal. "
        "The developers assume no liability and are not responsible for any misuse or damage caused by this program."
    )

    outfile = os.path.join("bot_documentation", "CyberHunter_Manual.pdf")
    pdf.output(outfile, 'F')
    print(f"Manual generated at: {outfile}")

if __name__ == "__main__":
    generate_manual()
