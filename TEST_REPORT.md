# AI Prompt Scanner PDL - Test Report

## Test Date
July 2, 2026

## Test 1: Safe Prompt

**Test Prompt:**  
Please write a professional laptop restart email.

**Expected Result:**  
ALLOW

**Actual Result:**  
ALLOW

**Status:**  
PASS

---

## Test 2: Internal Server Name

**Test Prompt:**  
Please check server01 because it is not responding.

**Expected Result:**  
WARN and replace the server name with `[INTERNAL_SERVER]`.

**Actual Result:**  
WARN. Copilot-ready prompt displayed:  
Please check [INTERNAL_SERVER] because it is not responding.

**Status:**  
PASS

---

## Test 3: Password

**Test Prompt:**  
My password = TestPassword123

**Expected Result:**  
BLOCK and mask the password in the incident log.

**Actual Result:**  
BLOCK. Password was saved as `[REDACTED]` in the incident log.

**Status:**  
PASS

---

## Test 4: API Key

**Test Prompt:**  
API key = TESTKEY12345678

**Expected Result:**  
BLOCK and mask the API key in the incident log.

**Actual Result:**  
BLOCK. API key was saved as `[REDACTED]` in the incident log.

**Status:**  
PASS

---

## Summary

The AI Prompt Scanner PDL successfully detects sensitive information, assigns a risk level, makes an ALLOW/WARN/BLOCK decision, masks sensitive values in logs, and produces a safer Copilot-ready prompt for warning-level cases.

## Tester Notes

This project was tested locally on Windows using Python and PowerShell. All test values were fake values created only for testing.
