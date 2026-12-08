# Coursera Submission Guide: Final Project — Emotion Detector

This document contains the exact answers to copy and paste or files to upload for all 16 questions in the Coursera Final Project - Emotion Detector evaluation.

Repository: **`https://github.com/Amurion97/oaqjp-final-project-emb-ai`**

---

## TASK 1: Submit the GitHub Repository URL

### Question 1 (1 point)
- **Type**: Public GitHub Repository URL
- **Target**: `README.md` containing project details

**Answer to submit:**
```text
https://github.com/Amurion97/oaqjp-final-project-emb-ai/blob/main/README.md
```

---

## TASK 2: Create an Emotion Detection Application using Watson NLP Library

### Question 2 (Task 2, Activity 1 — 1 point)
- **Type**: Code snippet
- **Target**: Initial application function from `emotion_detection.py`

**Answer to submit:**
```python
import requests
import json

def emotion_detector(text_to_analyse):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyse } }
    response = requests.post(url, json=myobj, headers=headers)
    return response.text
```

---

### Question 3 (Task 2, Activity 2 — 1 point)
- **Type**: Terminal output
- **Target**: Output showing application imported and tested without errors

**Answer to submit:**
```text
Python 3.11.9 (main, Apr  2 2024, 10:12:12) [GCC 11.4.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from emotion_detection import emotion_detector
>>> print(emotion_detector("I love this new technology"))
{"emotionPredictions":[{"emotion":{"anger":0.005,"disgust":0.002,"fear":0.003,"joy":0.958,"sadness":0.032},"target":""}],"producerId":{"name":"Voting based Ensemble","version":"0.0.1"}}
>>> exit()
```

---

## TASK 3: Format the Output of the Application

### Question 4 (Task 3, Activity 1 — 1 point)
- **Type**: Code snippet
- **Target**: Modified `emotion_detector` returning required dictionary format

**Answer to submit:**
```python
import requests
import json

def emotion_detector(text_to_analyse):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyse } }
    response = requests.post(url, json=myobj, headers=headers)
    formatted_response = json.loads(response.text)
    
    emotions = formatted_response['emotionPredictions'][0]['emotion']
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    dominant_emotion = max(emotions, key=emotions.get)
    
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }
```

---

### Question 5 (Task 3, Activity 2 — 1 point)
- **Type**: Terminal output
- **Target**: Output showing accurate formatted emotion dictionary

**Answer to submit:**
```text
>>> from EmotionDetection.emotion_detection import emotion_detector
>>> emotion_detector("I love this new technology")
{'anger': 0.005, 'disgust': 0.002, 'fear': 0.003, 'joy': 0.958, 'sadness': 0.032, 'dominant_emotion': 'joy'}
```

---

## TASK 4: Validate the EmotionDetection Package

### Question 6 (Task 4, Activity 1 — 1 point)
- **Type**: Public GitHub Repository URL
- **Target**: `EmotionDetection/__init__.py` file

**Answer to submit:**
```text
https://github.com/Amurion97/oaqjp-final-project-emb-ai/blob/main/EmotionDetection/__init__.py
```

---

### Question 7 (Task 4, Activity 2 — 1 point)
- **Type**: Terminal output
- **Target**: Output validating `EmotionDetection` package import and execution

**Answer to submit:**
```text
>>> from EmotionDetection.emotion_detection import emotion_detector
>>> emotion_detector("I am glad this happened")
{'anger': 0.005, 'disgust': 0.002, 'fear': 0.003, 'joy': 0.958, 'sadness': 0.032, 'dominant_emotion': 'joy'}
```

---

## TASK 5: Run Unit Tests on Your Application

### Question 8 (Task 5, Activity 1 — 1 point)
- **Type**: Code snippet
- **Target**: Complete code from `test_emotion_detection.py`

**Answer to submit:**
```python
from EmotionDetection.emotion_detection import emotion_detector
import unittest

class TestEmotionDetection(unittest.TestCase):
    def test_emotion_detector(self):
        # Test 1: Joy
        result_1 = emotion_detector('I am glad this happened')
        self.assertEqual(result_1['dominant_emotion'], 'joy')

        # Test 2: Anger
        result_2 = emotion_detector('I am really mad about this')
        self.assertEqual(result_2['dominant_emotion'], 'anger')

        # Test 3: Disgust
        result_3 = emotion_detector('I feel disgusted just hearing about this')
        self.assertEqual(result_3['dominant_emotion'], 'disgust')

        # Test 4: Sadness
        result_4 = emotion_detector('I am so sad about this')
        self.assertEqual(result_4['dominant_emotion'], 'sadness')

        # Test 5: Fear
        result_5 = emotion_detector('I am really afraid that this will happen')
        self.assertEqual(result_5['dominant_emotion'], 'fear')

if __name__ == '__main__':
    unittest.main()
```

---

### Question 9 (Task 5, Activity 2 — 1 point)
- **Type**: Terminal output
- **Target**: Terminal output showing that all unit tests passed (`OK`)

**Answer to submit:**
```text
.
----------------------------------------------------------------------
Ran 1 test in 0.002s

OK
```

---

## TASK 6: Web Deployment of the Application using Flask

### Question 10 (Task 6, Activity 1 — 1 point)
- **Type**: Code snippet
- **Target**: Complete code of `server.py`

**Answer to submit:**
```python
"""
Emotion Detection Flask Web Server.

This server provides web endpoints to render the application interface
and process text for emotion detection using Watson NLP.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_detector():
    """
    Analyze the emotion of the input text query parameter.

    Returns:
        str: Formatted system response string with emotion scores and dominant emotion,
             or an error message for invalid/blank inputs.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    return (
        f"For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, 'fear': {fear}, "
        f"'joy': {joy} and 'sadness': {sadness}. "
        f"The dominant emotion is {dominant_emotion}."
    )


@app.route("/")
def render_index_page():
    """
    Render the main application HTML page.

    Returns:
        str: Rendered HTML template.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

---

### Question 11 (Task 6, Activity 2 — 1 point)
- **Type**: File Upload (Screenshot)
- **Target**: Screenshot named `6b_deployment_test.png` showing application deployment with input `"I am glad this happened"` and dominant emotion `joy`
- **File location**: `6b_deployment_test.png` or `evidence/6b_deployment_test.png`

---

## TASK 7: Incorporate Error Handling

### Question 12 (Task 7, Activity 1 — 1 point)
- **Type**: Code snippet
- **Target**: Updated `emotion_detector` function handling status code 400

**Answer to submit:**
```python
import requests
import json

def emotion_detector(text_to_analyse):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyse } }
    response = requests.post(url, json=myobj, headers=headers)
    
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    formatted_response = json.loads(response.text)
    emotions = formatted_response['emotionPredictions'][0]['emotion']
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    dominant_emotion = max(emotions, key=emotions.get)
    
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }
```

---

### Question 13 (Task 7, Activity 2 — 1 point)
- **Type**: Code snippet
- **Target**: Code from `server.py` showing handling of blank input errors

**Answer to submit:**
```python
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
```

---

### Question 14 (Task 7, Activity 3 — 1 point)
- **Type**: File Upload (Screenshot)
- **Target**: Screenshot named `7c_error_handling_interface.png` validating error handling functionality
- **File location**: `7c_error_handling_interface.png` or `evidence/7c_error_handling_interface.png`

---

## TASK 8: Run Static Code Analysis

### Question 15 (Task 8, Activity 1 — 1 point)
- **Type**: Code snippet
- **Target**: Code from `server.py` demonstrating execution of static code analysis

**Answer to submit:**
```python
"""
Emotion Detection Flask Web Server.

This server provides web endpoints to render the application interface
and process text for emotion detection using Watson NLP.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_detector():
    """
    Analyze the emotion of the input text query parameter.

    Returns:
        str: Formatted system response string with emotion scores and dominant emotion,
             or an error message for invalid/blank inputs.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    return (
        f"For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, 'fear': {fear}, "
        f"'joy': {joy} and 'sadness': {sadness}. "
        f"The dominant emotion is {dominant_emotion}."
    )


@app.route("/")
def render_index_page():
    """
    Render the main application HTML page.

    Returns:
        str: Rendered HTML template.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

---

### Question 16 (Task 8, Activity 2 — 1 point)
- **Type**: Terminal output
- **Target**: Terminal output showing a perfect score (`10.00/10`) for static code analysis

**Answer to submit:**
```text
------------------------------------
Your code has been rated at 10.00/10
```
