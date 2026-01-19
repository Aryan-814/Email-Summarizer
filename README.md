# Student Inbox Classifier Automation

This Python script utilizes the **MobileRun** SDK to automate the process of organizing student emails on an Android device. It uses visual context and Large Language Models (LLMs) to scan Gmail, classify incoming messages, and generate a categorized summary in Google Keep Notes.

## Overview

The script performs the following automated workflow:
1.  **Scans Inbox:** Opens the Gmail app and identifies the 5 most recent unread emails.
2.  **Smart Classification:** Uses the `google/gemini-3-flash` model to analyze the Subject and Sender, categorizing them into:
    * **Urgent:** Exams, Deadlines, Professors
    * **Career:** Internships, Jobs
    * **Admin:** University updates
    * **Other:** Miscellaneous
3.  **Summarization:** Navigates to the Keep Notes app (or default Notes app) and creates a formatted "Student Inbox Summary" note.

##  Tech Stack
* **Python:** Core logic and automation.
* **ADB (Android Debug Bridge):** To install and control 
* **Mobilerun SDK:** Bridge to LLM agents for mobile UI analysis.
* **Google Gemini 3 Flash:** The Vision LLM used for high-speed, accurate email classification.

##  Setup & Installation

1.  **Prerequisites:**
    * Python 3.x installed.
    * `adb` installed and added to your system PATH.
    * An Android device (Physical or Emulator) connected with USB Debugging enabled.


2.  **Install Dependencies:**
    ```bash
    pip install droidrun
    pip install droidrun[mobilerun]
    ```

3.  **Configuration:**
    Open `App.py` and set your API Key:
    ```python
    os.environ["MOBILERUN_API_KEY"] = "YOUR_MOBILERUN_API_KEY"
    ```
## Use Case: The "Student Inbox Assistant"

This project addresses a common problem faced by university students: **Information Overload.**

Students constantly juggle emails from multiple sources—Professors, Learning Management Systems (LMS), University Administration, and Internship Recruiters—often buried under a pile of newsletters and spam.

### The Problem
* **Missed Deadlines:** Critical exam updates or assignment changes get lost in the noise.
* **Lost Opportunities:** Internship or job offers are missed because the subject line wasn't catchy enough.
* **Context Switching:** Checking email constantly disrupts study flow.

### The Solution
This automated agent acts as a **Personal Executive Assistant** for students. Instead of checking Gmail every hour, the script:
1.  **Filters the Noise:** It intelligently distinguishes between a generic university newsletter and a specific email from a Professor.
2.  **Centralizes Intelligence:** It aggregates all "Urgent" and "Career" related items into a single, clean To-Do list in the Notes app.
3.  **Visual Verification:** Unlike standard API scrapers, this agent "sees" the email app, allowing it to handle dynamic UI changes and interactions that traditional scripts cannot.

### Impact
By automating this routine, a student ensures they never miss an exam update or a job interview request, while maintaining focus on their actual coursework.
