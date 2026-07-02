import re
import getpass
import platform
from datetime import datetime

LOG_FILE = "incident_log.txt"


def detect_sensitive_data(prompt):
    findings = []

    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", prompt):
        findings.append("Email Address")

    if re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", prompt):
        findings.append("IP Address")

    if re.search(r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b", prompt):
        findings.append("Phone Number")

    if re.search(r"\b\d{3}-\d{2}-\d{4}\b", prompt):
        findings.append("SSN")

    if re.search(r"(?i)\b(password|passwd|pwd)\s*[:=]\s*\S+", prompt):
        findings.append("Password")

    if re.search(r"\b\d{1,2}/\d{1,2}/\d{4}\b|\b\d{4}-\d{2}-\d{2}\b", prompt):
        findings.append("Possible Date of Birth")

    if re.search(r"(?i)\b(api[_ -]?key|token|secret)\s*[:=]\s*[A-Za-z0-9_\-]{8,}", prompt):
        findings.append("API Key or Token")

    if re.search(r"(?i)\b(server|srv|app|db|sql|vpn)[-_]?[a-z0-9]{1,20}\b", prompt):
        findings.append("Possible Internal Server Name")

    return findings


def mask_sensitive_data(prompt):
    masked_prompt = prompt

    masked_prompt = re.sub(
        r"(?i)\b(password|passwd|pwd)\s*[:=]\s*\S+",
        r"\1 = [REDACTED]",
        masked_prompt
    )

    masked_prompt = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "***-**-****", masked_prompt)

    masked_prompt = re.sub(
        r"(?i)\b(api[_ -]?key|token|secret)\s*[:=]\s*[A-Za-z0-9_\-]{8,}",
        r"\1 = [REDACTED]",
        masked_prompt
    )

    masked_prompt = re.sub(
        r"(?i)\b(server|srv|app|db|sql|vpn)[-_]?[a-z0-9]{1,20}\b",
        "[INTERNAL_SERVER]",
        masked_prompt
    )

    return masked_prompt


def calculate_risk_score(findings):
    score = 0

    for item in findings:
        if item in ["SSN", "Password", "API Key or Token"]:
            score += 5
        elif item == "Possible Internal Server Name":
            score += 3
        else:
            score += 2

    if "Possible Internal Server Name" in findings:
        level = "MEDIUM"
    elif score >= 7:
        level = "HIGH"
    elif score >= 4:
        level = "MEDIUM"
    else:
        level = "LOW"

    return score, level


def get_decision(level):
    if level == "HIGH":
        return "BLOCK"
    if level == "MEDIUM":
        return "WARN"
    return "ALLOW"


def log_incident(prompt, findings, score, level, decision):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    username = getpass.getuser()
    computer_name = platform.node()
    operating_system = platform.system()
    masked_prompt = mask_sensitive_data(prompt)

    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write("\n" + "=" * 50 + "\n")
        log_file.write(f"Date and Time: {current_time}\n")
        log_file.write(f"Username: {username}\n")
        log_file.write(f"Computer Name: {computer_name}\n")
        log_file.write(f"Operating System: {operating_system}\n")
        log_file.write(f"Detected Data: {', '.join(findings)}\n")
        log_file.write(f"Risk Score: {score}\n")
        log_file.write(f"Risk Level: {level}\n")
        log_file.write(f"Decision: {decision}\n")
        log_file.write(f"Prompt: {masked_prompt}\n")


def scan_prompt(user_prompt):
    results = detect_sensitive_data(user_prompt)

    if results:
        score, level = calculate_risk_score(results)
        decision = get_decision(level)

        print("\nWARNING: Sensitive data detected:", ", ".join(results))
        print("Risk Score:", score)
        print("Risk Level:", level)
        print("Decision:", decision)

        log_incident(user_prompt, results, score, level, decision)

        if decision == "BLOCK":
            print("\nPROMPT BLOCKED: Remove sensitive information before using an AI tool.")
        elif decision == "WARN":
            print("\nWARNING: Review the prompt before using an AI tool.")
            print("\nCOPILOT-READY PROMPT:")
            print(mask_sensitive_data(user_prompt))
        else:
            print("\nPROMPT ALLOWED: You may continue.")
            print("\nCOPILOT-READY PROMPT:")
            print(user_prompt)
    else:
        print("\nSAFE: No sensitive data detected.")
        print("Decision: ALLOW")
        print("PROMPT ALLOWED: You may continue.")
        print("\nCOPILOT-READY PROMPT:")
        print(user_prompt)


print("=" * 50)
print("AI PROMPT SCANNER PDL")
print("=" * 50)

while True:
    user_prompt = input("\nEnter a prompt to scan: ")
    scan_prompt(user_prompt)

    again = input("\nScan another prompt? (yes/no): ").strip().lower()

    if again not in ["yes", "y"]:
        print("\nScanner closed. Incident log saved.")
        break
