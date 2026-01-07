# Automated Ethical Penetration Testing Bot

## ⚠️ Disclaimer
**This tool is for educational and authorized testing purposes ONLY.** 
Ensure you have explicit written permission from the owner of the target system before running any scans. 
Unauthorized scanning is illegal and unethical. The authors identify no liability for misuse.

## Description
This is a modular framework for automated security reconnaissance and basic vulnerability assessment. It helps security professionals automate repetitive tasks.

## Features
- **Reconnaissance**: Basic port scanning and banner grabbing.
- **Web Analysis**: Checks for common security headers.
- **Reporting**: Generates actionable reports in JSON/Text format.

## Usage
```bash
python main.py --target <TARGET_IP_OR_URL> --scan-type [recon|web|full]
```
