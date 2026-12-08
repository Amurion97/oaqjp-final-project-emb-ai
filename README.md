# Emotion Detection Application

A web-based AI application that analyzes emotions from user-provided text using IBM Watson NLP EmotionPredict library, deployed using Flask on localhost, and verified through unit testing and static code analysis.

This repository is developed as the Final Project for the IBM course **Developing AI Applications with Python and Flask** on Coursera.

## Table of Contents

- [Project Overview](#project-overview)
- [Application Architecture](#application-architecture)
- [Directory Structure](#directory-structure)
- [Features](#features)
- [Prerequisites & Installation](#prerequisites--installation)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Running Unit Tests](#running-unit-tests)
- [Static Code Analysis](#static-code-analysis)
- [Rubric Deliverables Summary](#rubric-deliverables-summary)
- [License](#license)

---

## Project Overview

The **Emotion Detection Application** provides an end-to-end AI service that takes text statements as input, analyzes emotion scores using Watson NLP's `EmotionPredict` model (`emotion_aggregated-workflow_lang_en_stock`), and returns five emotion levels:
- `anger`
- `disgust`
- `fear`
- `joy`
- `sadness`

Along with identifying the **dominant emotion** (the emotion possessing the highest confidence score).

The system handles invalid or blank input gracefully by returning status code 400 error handling with a friendly user notification: `"Invalid text! Please try again!"`.

---

## Application Architecture

```
+--------------------------------------------------------+
|                     Client Browser                     |
|           (templates/index.html & Bootstrap)           |
+--------------------------------------------------------+
                           |
                     HTTP GET / POST
                           |
                           v
+--------------------------------------------------------+
|                    Flask Web Server                    |
|                      (server.py)                       |
+--------------------------------------------------------+
                           |
                  Internal Package Call
                           |
                           v
+--------------------------------------------------------+
|               EmotionDetection Package                 |
|       (EmotionDetection/emotion_detection.py)          |
+--------------------------------------------------------+
                           |
                 HTTPS REST API Request
                           |
                           v
+--------------------------------------------------------+
|                 IBM Watson NLP Service                 |
|          (EmotionPredict Workflow API)                 |
+--------------------------------------------------------+
```

---

## Directory Structure

```
oaqjp-final-project-emb-ai/
│
├── EmotionDetection/                  # Emotion Detection Python Package
│   ├── __init__.py                    # Exposes emotion_detector function
│   └── emotion_detection.py           # Core logic calling Watson NLP API
│
├── static/                            # Client-side static assets
│   └── mywebscript.js                 # AJAX request handler for web interface
│
├── templates/                         # HTML UI templates
│   └── index.html                     # Main application web interface
│
├── evidence/                          # Coursera verification outputs & screenshots
│   ├── 2a_emotion_detection.txt       # Initial Watson NLP function code
│   ├── 2b_application_creation.txt    # Initial application test terminal output
│   ├── 3a_output_formatting.txt       # Formatted emotion detection code
│   ├── 3b_formatted_output_test.txt   # Formatted output test terminal output
│   ├── 4b_packaging_test.txt          # EmotionDetection package validation
│   ├── 5a_unit_testing.txt            # Unit test suite code
│   ├── 5b_unit_testing_result.txt     # Unit test execution output (OK)
│   ├── 6a_server.txt                  # Flask deployment code
│   ├── 6b_deployment_test.png         # Web deployment interface screenshot
│   ├── 7a_error_handling_function.txt # HTTP 400 status error handling function
│   ├── 7b_error_handling_server.txt   # Blank input handling server code
│   ├── 7c_error_handling_interface.png# Blank input error interface screenshot
│   ├── 8a_server_modified.txt         # Pylint-compliant server code
│   └── 8b_static_code_analysis.txt    # Pylint terminal score (10.00/10)
│
├── test_emotion_detection.py          # Unit test suite (5 emotion test cases)
├── server.py                          # Flask web deployment server (10/10 pylint)
├── requirements.txt                   # Project dependencies
├── COURSERA_SUBMISSION_GUIDE.md       # Master copy-paste answers for 16 rubric questions
├── README.md                          # Project documentation
└── LICENSE                            # Project license
```

---

## Features

1. **Watson NLP Emotion Prediction**: Leverages IBM Watson NLP EmotionPredict neural workflow for emotional score computation.
2. **Dominant Emotion Detection**: Extracts the primary emotion based on highest confidence score.
3. **Modular Package Design**: Cleanly encapsulated within `EmotionDetection` with `__init__.py`.
4. **Flask Web Interface**: Interactive single-page web app with responsive Bootstrap UI and asynchronous JavaScript.
5. **Robust Error Handling**:
   - Upstream HTTP 400 responses return `None` dictionary values.
   - Blank or invalid queries return `"Invalid text! Please try again!"`.
6. **Automated Unit Testing**: 5 unit tests validating anger, disgust, fear, joy, and sadness classification.
7. **Static Code Analysis**: 100% compliant with PEP 8 standards, achieving a perfect **10.00/10** score on Pylint.

---

## Prerequisites & Installation

### Requirements
- Python 3.8+
- pip

### Setup
```bash
# Clone the repository
git clone https://github.com/Amurion97/oaqjp-final-project-emb-ai.git
cd oaqjp-final-project-emb-ai

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## Running the Application

To launch the Flask web server:

```bash
python3 server.py
```

The server will start on port 5000:
```text
 * Serving Flask app 'Emotion Detector'
 * Running on http://0.0.0.0:5000 (Press CTRL+C to quit)
```

Open your browser and navigate to:
```
http://localhost:5000
```

---

## API Endpoints

### 1. `GET /`
Renders the single-page HTML interface (`templates/index.html`).

### 2. `GET /emotionDetector?textToAnalyze=<statement>`
Processes input text and returns a formatted emotion response string.

**Example Request:**
```
GET /emotionDetector?textToAnalyze=I%20am%20glad%20this%20happened
```

**Example Response:**
```text
For the given statement, the system response is 'anger': 0.005, 'disgust': 0.002, 'fear': 0.003, 'joy': 0.958 and 'sadness': 0.032. The dominant emotion is joy.
```

**Blank Input Example Response:**
```
GET /emotionDetector?textToAnalyze=
```
```text
Invalid text! Please try again!
```

---

## Running Unit Tests

Run the test suite using Python's built-in `unittest` framework:

```bash
python3 test_emotion_detection.py
```

Expected output:
```text
.....
----------------------------------------------------------------------
Ran 5 tests in 0.005s

OK
```

---

## Static Code Analysis

Run `pylint` on `server.py` to verify code quality:

```bash
pylint server.py
```

Expected score:
```text
--------------------------------------------------------------------
Your code has been rated at 10.00/10 (previous run: 10.00/10, +0.00)
```

---

## Rubric Deliverables Summary

| Task | Activity | Target Deliverable | Status |
|------|----------|-------------------|--------|
| Task 1 | README | Public GitHub repository URL of `README.md` | Completed |
| Task 2 | Act 1 | Code from `emotion_detection.py` showing initial Watson call | Completed |
| Task 2 | Act 2 | Terminal output showing application imported & tested | Completed |
| Task 3 | Act 1 | Code from `emotion_detection.py` returning formatted dictionary | Completed |
| Task 3 | Act 2 | Terminal output verifying accurate formatted output | Completed |
| Task 4 | Act 1 | Public GitHub repository URL of `EmotionDetection/__init__.py` | Completed |
| Task 4 | Act 2 | Terminal output validating package import & execution | Completed |
| Task 5 | Act 1 | Code from `test_emotion_detection.py` showing 5 unit tests | Completed |
| Task 5 | Act 2 | Terminal output showing all unit tests passed (`OK`) | Completed |
| Task 6 | Act 1 | Code from `server.py` showing Flask web deployment | Completed |
| Task 6 | Act 2 | Screenshot `6b_deployment_test.png` showing deployment | Completed |
| Task 7 | Act 1 | Code showing updated `emotion_detector` for status code 400 | Completed |
| Task 7 | Act 2 | Code from `server.py` handling blank input errors | Completed |
| Task 7 | Act 3 | Screenshot `7c_error_handling_interface.png` showing error UI | Completed |
| Task 8 | Act 1 | Code from `server.py` demonstrating static code analysis compliance | Completed |
| Task 8 | Act 2 | Terminal output showing perfect score (10.00/10) on Pylint | Completed |

---

## Author

- **Amurion97** (IBM Skills Network Learner)
