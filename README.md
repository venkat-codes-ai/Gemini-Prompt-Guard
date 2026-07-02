# AI Prompt Scanner PDL

## Project Purpose
AI Prompt Scanner PDL is a Python-based security tool designed for End User Computing (EUC) and IT support environments. It scans user prompts before they are entered into AI tools such as Microsoft Copilot.

## Security Checks
The tool detects:
- Email addresses
- IP addresses
- Phone numbers
- Social Security Numbers (SSNs)
- Passwords
- Possible dates of birth
- API keys, tokens, and secrets
- Possible internal server names

## Risk Decisions
- ALLOW: No sensitive data detected.
- WARN: Possible internal server information detected. The tool masks the server name in the Copilot-ready prompt.
- BLOCK: High-risk data such as passwords, SSNs, or API keys detected.

## Incident Logging
The tool records security incidents in `incident_log.txt` with:
- Date and time
- Windows username
- Computer name
- Operating system
- Detected data types
- Risk score and level
- Security decision
- Masked prompt only

## How to Run
1. Double-click `run_scanner.bat`
2. Enter a prompt to scan.
3. Review the ALLOW, WARN, or BLOCK decision.
4. Use only the Copilot-ready prompt when it is safe.

## Test Results
- Safe prompt: ALLOW
- Internal server name: WARN and replaced with `[INTERNAL_SERVER]`
- Password or API key: BLOCK
- Sensitive values are masked in the incident log

## Technology Used
- Python 3
- Regular Expressions (Regex)
- PowerShell
- Windows Batch File
