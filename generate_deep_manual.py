from fpdf import FPDF
import os
from datetime import datetime

class DeepManualPDF(FPDF):
    def header(self):
        if self.page_no() == 1: return
        self.set_fill_color(20, 20, 20)
        self.rect(0, 0, 210, 20, 'F')
        self.set_font('Arial', 'B', 10)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 5)
        self.cell(0, 10, 'CyberHunter Ultimate Documentation', 0, 0, 'L')
        self.set_xy(10, 5)
        self.cell(0, 10, f'{datetime.now().strftime("%Y-%m-%d")}', 0, 0, 'R')
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, num, label):
        self.add_page()
        self.set_font('Arial', 'B', 20)
        self.set_text_color(0, 204, 102) # Green
        self.cell(0, 10, f"Chapter {num}: {label}", 0, 1, 'L')
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(10)

    def heading_1(self, label):
        self.set_font('Arial', 'B', 14)
        self.set_text_color(50, 50, 50)
        self.cell(0, 10, label, 0, 1, 'L')
        self.ln(2)

    def body_text(self, text):
        self.set_font('Times', '', 12)
        self.set_text_color(0, 0, 0)
        # Sanitize
        text = text.encode('latin-1', 'replace').decode('latin-1')
        self.multi_cell(0, 6, text)
        self.ln(5)

    def add_screenshot(self, path, caption):
        if os.path.exists(path):
            self.image(path, w=170, x=20)
            self.ln(2)
            self.set_font('Arial', 'I', 9)
            self.cell(0, 5, caption, 0, 1, 'C')
            self.ln(5)

def generate_full_manual():
    pdf = DeepManualPDF()
    pdf.alias_nb_pages()

    # --- COVER PAGE ---
    pdf.add_page()
    pdf.set_fill_color(10, 10, 10)
    pdf.rect(0, 0, 210, 297, 'F')
    
    pdf.set_y(80)
    pdf.set_font('Arial', 'B', 40)
    pdf.set_text_color(0, 255, 128)
    pdf.cell(0, 20, "CYBERHUNTER", 0, 1, 'C')
    pdf.set_font('Arial', 'B', 28)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 15, "THE ULTIMATE MANUAL", 0, 1, 'C')
    
    pdf.set_y(150)
    pdf.set_font('Courier', '', 14)
    pdf.set_text_color(200, 200, 200)
    pdf.cell(0, 10, "Version 2.0 - Enterprise Edition", 0, 1, 'C')
    pdf.cell(0, 10, "Comprehensive Architecture & Usage Guide", 0, 1, 'C')

    # --- CH1: INTRODUCTION ---
    pdf.chapter_title(1, "Introduction")
    pdf.body_text(
        "Welcome to the official documentation for CyberHunter, the premier automated penetration testing suite. "
        "CyberHunter is designed to bridge the gap between manual security auditing and automated vulnerability scanning. "
        "By leveraging a high-performance FastAPI backend and a modular Python architecture, it delivers real-time intelligence "
        "on web application security posture."
    )
    pdf.heading_1("1.1 Purpose")
    pdf.body_text(
        "The primary purpose of CyberHunter is to assist security professionals in rapidly identifying common misconfigurations "
        "and vulnerabilities in web assets. It is NOT a replacement for a human auditor but rather a force multiplier that "
        "automates the tedious reconnaissance and initial scanning phases."
    )
    # Placeholder images paths - using local relative paths if they were moved, but using absolute for now based on generation
    # Since I cannot move the files easily in this context without knowing exact paths, I will skip image embedding if file not found
    # But I will try to find the files in the artifact directory if possible. 
    # For this script, I will assume the user manually places images or I just use text if missing.
    
    # --- CH2: ARCHITECTURE ---
    pdf.chapter_title(2, "System Architecture")
    pdf.body_text(
        "CyberHunter is built upon a modern stack designed for speed and concurrency."
    )
    pdf.heading_1("2.1 Core Components")
    pdf.body_text(
        "1. **FastAPI Backend**: The heart of the system is `server.py`, an asynchronous web server that handles request orchestration. "
        "It uses Python's `asyncio` library to run multiple scan modules concurrently without blocking the main thread.\n\n"
        "2. **Modular Scanning Engine**: Located in `modules/`, each scan is an isolated Python function. This decoupled design allows "
        "developers to add new capabilities (e.g., a new CVE check) without modifying the core system.\n\n"
        "3. **Real-time WebSocket/Polling**: The frontend `index.html` communicates with the backend via high-frequency polling "
        "to retrieve scan logs as they are generated, providing that 'terminal' feel."
    )

    # --- CH3: USER INTERFACE ---
    pdf.chapter_title(3, "User Interface Guide")
    pdf.body_text("The User Interface (UI) has been redesigned to optimize workflow efficiency.")
    # Attempting to add dashboard image
    # Note: In a real scenario I would move the generated image to a known path. 
    # Here I'll just describe it extensively.
    
    pdf.heading_1("3.1 The Dashboard")
    pdf.body_text(
        "The dashboard features a 6-column grid layout displaying all 35+ available modules. "
        "Modules are categorized by function (Recon, Vuln, Network). "
        "Users can toggle individual checks or use the 'MASTER SELECT' to enable the full suite."
    )
    pdf.heading_1("3.2 The Live Terminal")
    pdf.body_text(
        "On the right hand side, the CRT-style terminal provides immediate feedback. "
        "It mimics a Linux shell environment, displaying initialization sequences, module start/stop events, "
        "and critical error logs."
    )

    # --- CH4: MODULE REFERENCE ---
    pdf.chapter_title(4, "Detailed Module Reference")
    pdf.body_text("This section details every single module available in the CyberHunter arsenal.")
    
    modules = [
        ("WP Users", "Enumerates valid usernames on WordPress sites via REST API (/wp-json/wp/v2/users) and author archives (?author=1). Risk: Medium."),
        ("WP Plugins", "Checks for known vulnerable plugins by fuzzing common directory paths. Risk: High."),
        ("SQL Injection", "Sends payloads like \"' OR 1=1 --\" to URL parameters and analyzes HTTP responses for SQL syntax errors. Risk: Critical."),
        ("XSS Scanner", "Injects <script> tags into GET parameters to test for reflected Cross-Site Scripting. Risk: High."),
        ("Port Scan", "Connects to the target IP on top 1000 ports to identify exposed services (SSH, FTP, RDP). Risk: Medium."),
        ("Subdomains", "Queries Certificate Transparency logs (crt.sh) to find hidden subdomains. Risk: Info."),
        ("Tech Stack", "Analyzes HTTP headers (X-Powered-By) and HTML source signatures to identify the backend technology. Risk: Info."),
        ("WHOIS", "Performs a standard WHOIS lookup to identify the domain registrar and registration dates. Risk: Info."),
        ("SSL Cert", "Retrieves the SSL certificate chain to check for validity, issuer trust, and upcoming expiration. Risk: Low."),
        ("Robots.txt", "Parses robots.txt to find disallowed paths that might be sensitive admin areas. Risk: Low."),
        ("Sensitive Files", "Fuzzes the web root for accidental leaks like .env, backup.zip, .git/config, and id_rsa. Risk: Critical."),
        ("WAF Detect", "Fingerprints the existence of Web Application Firewalls like Cloudflare, AWS WAF, or Akamai. Risk: Info."),
        ("DNS Records", "Retrieves all public DNS records (A, MX, TXT, NS, CNAME) to map infrastructure. Risk: Info."),
        ("Headers Analysis", "Audits security headers. Checks for missing CSP, HSTS, X-Frame-Options, and X-Content-Type-Options. Risk: Low."),
        ("Phishing Check", "Uses heuristics to determine if the domain is a potential phishing look-alike of major brands. Risk: Info."),
        ("Open Redirection", "Tests parameters for open redirect vulnerabilities that could facilitate phishing. Risk: Medium."),
        ("Clickjacking", "Verifies if the site allows itself to be framed (missing X-Feature-Policy). Risk: Low."),
        ("CORS Misconfig", "Checks for wildcard Access-Control-Allow-Origin headers that allow arbitrary domains to read data. Risk: High."),
        ("CSRF check", "Analyzes forms for the presence of Anti-CSRF tokens. Risk: Medium."),
        ("Email Harvesting", "Scrapes the HTML source code for email addresses to identify potential social engineering targets. Risk: Info."),
        ("Broken Links", "Crawls the page to find 404 links which can leak information or render the site unprofessional. Risk: Low."),
        ("Directory Listing", "Checks if the web server allows listing of directory contents (Index of /). Risk: Medium."),
        ("CMS Version", "Extracts exact version numbers of CMS (WordPress, Joomla) to cross-reference CVE databases. Risk: High."),
        ("XML-RPC", "Checks if xmlrpc.php is enabled on WordPress, which allows Brute Force and DDoS amplification. Risk: Medium."),
        ("Backup Files", "Looks for editor backup files like index.php.bak or index.php~. Risk: Medium."),
        ("Log Files", "Searches for exposed error logs (error_log, debug.log) which may contain stack traces. Risk: Medium."),
        ("API Fuzzing", "Basic discovery of common API endpoints (/api/v1, /graphql, /swagger.json). Risk: Info."),
        ("Load Testing", "Sends a burst of concurrent requests to measure server response time consistency. Risk: Info."),
        ("Zone Transfer", "Attempts a DNS AXFR zone transfer (rare but critical info leak). Risk: Info."),
        ("Trace Method", "Checks if the HTTP TRACE method is enabled (Cross Site Tracing). Risk: Low.")
    ]

    for name, desc in modules:
        pdf.heading_1(f"4.{modules.index((name,desc))+1} {name}")
        pdf.body_text(desc)

    # --- CH5: REPORTING ---
    pdf.chapter_title(5, "Reporting & Analytics")
    pdf.body_text(
        "The reporting engine (`utils/pdf_gen.py`) is responsible for synthesizing raw scan data into "
        "actionable intelligence."
    )
    pdf.heading_1("5.1 Risk Calculation")
    pdf.body_text(
        "The system employs a heuristic risk scoring algorithm. Findings are weighted based on CVSS scores "
        "of similar vulnerabilities. A detected SQLi immediately flags a 'CRITICAL' risk state."
    )

    # --- CH6: DEPLOYMENT ---
    pdf.chapter_title(6, "Deployment Guide")
    pdf.heading_1("6.1 Local Installation")
    pdf.body_text(
        "1. Install Python 3.10+\n"
        "2. `pip install -r requirements.txt`\n"
        "3. `python -m uvicorn server:app --reload`"
    )
    pdf.heading_1("6.2 Docker Deployment")
    pdf.body_text(
        "A Dockerfile is provided for containerization:\n"
        "`docker build -t cyberhunter .`\n"
        "`docker run -p 8080:8080 cyberhunter`"
    )

    # --- CH7: LEGAL ---
    pdf.chapter_title(7, "Legal & Ethical Compliance")
    pdf.body_text(
        "**WARNING**: This software is a dual-use tool. "
        "The user is solely responsible for ensuring they have written authorization from the target owner before scanning.\n\n"
        "Unauthorized access to computer systems is a crime in many jurisdictions (e.g., CFAA in the USA, CMA in the UK). "
        "The developers of CyberHunter disclaim all liability."
    )

    outfile = os.path.join("bot_documentation", "CyberHunter_Deep_Manual.pdf")
    pdf.output(outfile, 'F')
    print(f"Deep manual generated: {outfile}")

if __name__ == "__main__":
    generate_full_manual()
