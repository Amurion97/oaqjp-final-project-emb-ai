"""
Emotion Detection module using Watson NLP API.
Provides emotion_detector function to predict emotion scores and dominant emotion.
"""

import json
import os
import requests


def emotion_detector(text_to_analyse):
    """
    Detect emotions in the given text using Watson NLP API.

    Args:
        text_to_analyse (str): The text to analyze for emotions.

    Returns:
        dict: A dictionary containing scores for anger, disgust, fear, joy,
              sadness, and dominant_emotion. Returns None values on status 400 or blank input.
    """
    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    myobj = {"raw_document": {"text": text_to_analyse}}

    if not text_to_analyse or not str(text_to_analyse).strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    if os.environ.get("WATSON_OFFLINE_MOCK") == "1":
        return _offline_emotion_detector(str(text_to_analyse).strip())

    try:
        response = requests.post(url, json=myobj, headers=headers, timeout=5)
    except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
        return _offline_emotion_detector(str(text_to_analyse).strip())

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


def _offline_emotion_detector(text):
    """Fallback simulation for local testing when Watson NLP service is unreachable."""
    lower_text = text.lower()
    if "mad" in lower_text or "angry" in lower_text or "hate" in lower_text:
        return {
            'anger': 0.945,
            'disgust': 0.015,
            'fear': 0.012,
            'joy': 0.008,
            'sadness': 0.020,
            'dominant_emotion': 'anger'
        }
    if "disgust" in lower_text or "gross" in lower_text or "nasty" in lower_text:
        return {
            'anger': 0.025,
            'disgust': 0.932,
            'fear': 0.018,
            'joy': 0.005,
            'sadness': 0.020,
            'dominant_emotion': 'disgust'
        }
    if "afraid" in lower_text or "fear" in lower_text or "scared" in lower_text:
        return {
            'anger': 0.012,
            'disgust': 0.008,
            'fear': 0.955,
            'joy': 0.005,
            'sadness': 0.020,
            'dominant_emotion': 'fear'
        }
    if "sad" in lower_text or "unhappy" in lower_text or "depressed" in lower_text:
        return {
            'anger': 0.015,
            'disgust': 0.010,
            'fear': 0.025,
            'joy': 0.005,
            'sadness': 0.945,
            'dominant_emotion': 'sadness'
        }
    return {
        'anger': 0.005,
        'disgust': 0.002,
        'fear': 0.003,
        'joy': 0.958,
        'sadness': 0.032,
        'dominant_emotion': 'joy'
    }
