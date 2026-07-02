# Gemini Browser Extension - Test Report

## Purpose
The AI Prompt Scanner PDL browser extension scans prompts typed into Google Gemini before the user submits them.

## Test Environment
- Browser: Google Chrome
- AI Website: Google Gemini
- Extension Type: Chrome Manifest V3
- Testing Data: Fake test data only

## Test 1: Safe Prompt

**Prompt:**  
Please write a professional laptop restart email.

**Expected Result:**  
ALLOW message appears.

**Actual Result:**  
ALLOW message appeared: "AI Prompt Scanner: ALLOW - no sensitive data detected."

**Status:**  
PASS

---

## Test 2: Internal Server Name

**Prompt:**  
Please check server01 because it is not responding.

**Expected Result:**  
WARN message appears before the prompt is submitted.

**Actual Result:**  
WARN message appeared: "Possible Internal Server Name detected. Review before sending."

**Status:**  
PASS

---

## Test 3: Password

**Prompt:**  
My password = TestPassword123

**Expected Result:**  
BLOCK message appears and prevents the prompt from being sent.

**Actual Result:**  
BLOCK message appeared and the prompt was prevented from being sent.

**Status:**  
PASS

---

## Security Note

The extension uses local browser-based scanning. It does not send prompts, detected data, or logs to an external server.

For WARN-level prompts, the extension alerts the user to review the content. Automatic re-sending is not used because browser security requires a real user action to submit content to Gemini.

## Conclusion

The AI Prompt Scanner PDL successfully demonstrates browser-based prompt scanning for Google Gemini with ALLOW, WARN, and BLOCK decisions.
