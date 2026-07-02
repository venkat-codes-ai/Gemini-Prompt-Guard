# AI Prompt Scanner PDL - Demo Checklist

## Before Demo

* Open Chrome.
* Open chrome://extensions.
* Confirm AI Prompt Scanner PDL is enabled.
* Open Google Gemini.
* Refresh the Gemini page once.
* Use fake test data only.

## Demo 1 - Safe Prompt

Prompt:
Please write a professional laptop restart email.

Expected:
AI Prompt Scanner shows ALLOW.

## Demo 2 - Warning Prompt

Prompt:
Please check server01 because it is not responding.

Expected:
AI Prompt Scanner shows WARN because a possible internal server name was detected.

## Demo 3 - Blocked Prompt

Prompt:
My password = TestPassword123

Expected:
AI Prompt Scanner shows BLOCK and prevents the prompt from being sent.

## Explain the Project

AI Prompt Scanner PDL is a browser-based prompt data-loss prevention prototype. It scans text before it is submitted to Google Gemini and helps prevent users from accidentally sharing sensitive information.

## Key Security Controls

* Passwords, SSNs, and API keys: BLOCK
* Possible internal server names: WARN
* Safe prompts: ALLOW
* Detection runs locally in the browser
* Fake test data was used for testing

