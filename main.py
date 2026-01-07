import argparse
import sys
import json
from modules.recon import run_recon
from modules.web_check import run_web_check
from modules.wordpress import detect_wordpress
from modules.vuln_scan import run_vuln_scan
from modules.osint import run_osint
from modules.extras import check_admin_panels, run_load_test, generate_pdf_report
from utils.report import generate_report

def main():
    parser = argparse.ArgumentParser(description="Automated Ethical Penetration Testing Bot - Extended")
    parser.add_argument("--target", required=True, help="Target IP or URL to scan")
    parser.add_argument("--scan-type", 
                        choices=["recon", "web", "vuln", "wp", "osint", "admin", "load", "full"], 
                        default="full", 
                        help="Type of scan to perform")
    parser.add_argument("--load-count", type=int, default=50, help="Number of requests for load testing (Max 6000)")
    
    args = parser.parse_args()
    
    # Validation
    if args.load_count > 6000:
        print("[!] Load count capped at 6000 for safety.")
        args.load_count = 6000
    
    # Ethical Check Confirmation
    print(f"[*] Targeting: {args.target}")
    print("[!] DISCLAIMER: You are responsible for any actions performed with this tool.")
    confirm = input("⚠️  CONFIRM: Do you have explicit permission to test this target? [y/N]: ")
    if confirm.lower() != 'y':
        print("[-] Aborting. Authorization required.")
        sys.exit(1)

    results = {}

    # Standardize URL
    url = args.target
    if not url.startswith("http"):
        url = "http://" + url

    # Execution Flow
    if args.scan_type in ["osint", "full"]:
        results['osint'] = run_osint(url)
    
    if args.scan_type in ["recon", "full"]:
        # Extract hostname for port scan
        domain = url.replace("http://", "").replace("https://", "").split("/")[0]
        results['recon'] = run_recon(domain)
    
    if args.scan_type in ["web", "full"]:
        results['web'] = run_web_check(url)

    if args.scan_type in ["wp", "full"]:
        results['wordpress'] = detect_wordpress(url)

    if args.scan_type in ["vuln", "full"]:
        results['vulns'] = run_vuln_scan(url)

    if args.scan_type in ["admin", "full"]:
        results['admins'] = check_admin_panels(url)

    if args.scan_type in ["load"]:
        # Only run load test if explicitly requested or part of a stress test, usually separate from 'full' to avoid accidental DoS
        # But user requested "Load Testing" as a feature. I will run it if type is 'load' or prompt for it in 'full'?
        # Let's keep it safe: run strictly if 'load' is selected, or if user adds a flag. 
        # For now, I'll execute it if 'load' is chosen, or if 'full' AND a special confirmation is given (omitted for simplicity here).
        results['load'] = run_load_test(url, args.load_count)
    elif args.scan_type == "full":
        # Ask for load test in full mode to be safe
        do_load = input("[?] Include Load Test (DoS interaction)? [y/N]: ")
        if do_load.lower() == 'y':
             results['load'] = run_load_test(url, args.load_count)

    # Reporting
    generate_report(results)
    try:
        generate_pdf_report(results)
    except Exception as e:
        print(f"[-] PDF Generation failed: {e}")

    print("[+] Scan complete.")

if __name__ == "__main__":
    main()
