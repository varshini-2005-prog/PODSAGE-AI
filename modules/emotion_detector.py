"""
🧠 EMOTION DETECTION MODULE
Detects sentiment/emotion (Positive, Negative, Neutral) from text using TextBlob
"""

from textblob import TextBlob
from nltk.tokenize import sent_tokenize
import nltk

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')


class EmotionDetector:
    """
    Detect emotions and sentiment from text
    
    Uses TextBlob which provides:
    - Polarity: -1 (negative) to +1 (positive)
    - Subjectivity: 0 (objective) to 1 (subjective)
    """
    
    @staticmethod
    def get_sentiment(text):
        """
        Analyze sentiment of text
        
        Args:
            text (str): Input text
            
        Returns:
            dict: Contains polarity, subjectivity, and emotion label
        """
        
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Classify emotion based on polarity
        if polarity > 0.1:
            emotion = "POSITIVE 😊"
        elif polarity < -0.1:
            emotion = "NEGATIVE 😞"
        else:
            emotion = "NEUTRAL 😐"
        
        return {
            "polarity": round(polarity, 2),
            "subjectivity": round(subjectivity, 2),
            "emotion": emotion
        }
    
    
    @staticmethod
    def analyze_sentences(text):
        """
        Analyze emotion of each sentence
        
        Args:
            text (str): Input text
            
        Returns:
            list: Sentiment for each sentence
        """
        
        sentences = sent_tokenize(text)
        sentence_emotions = []
        
        for sentence in sentences:
            blob = TextBlob(sentence)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                emotion = "POSITIVE"
            elif polarity < -0.1:
                emotion = "NEGATIVE"
            else:
                emotion = "NEUTRAL"
            
            sentence_emotions.append({
                "sentence": sentence,
                "polarity": round(polarity, 2),
                "emotion": emotion
            })
        
        return sentence_emotions


def detect_emotion(text):
    """
    Main function to detect emotion from text
    
    Args:
        text (str): Input text
        
    Returns:
        dict: Overall sentiment and per-sentence breakdown
    """
    
    detector = EmotionDetector()
    
    # Get overall sentiment
    overall = detector.get_sentiment(text)
    
    # Get sentence-level sentiment
    sentence_emotions = detector.analyze_sentences(text)
    
    # Calculate average emotion across sentences
    polarities = [s["polarity"] for s in sentence_emotions]
    avg_polarity = sum(polarities) / len(polarities) if polarities else 0
    
    return {
        "overall": overall,
        "average_polarity": round(avg_polarity, 2),
        "sentence_emotions": sentence_emotions,
        "total_sentences": len(sentence_emotions)
    }


if __name__ == "__main__":
    # Test the module
    sample_text = "I love this podcast! It's amazing and inspiring. But some parts were confusing."
    
    result = detect_emotion(sample_text)
    print("Overall Sentiment:", result["overall"]["emotion"])
    print("Polarity:", result["overall"]["polarity"])
    print("\nPer-Sentence Analysis:")
    for s in result["sentence_emotions"]:
        print(f"  {s['sentence']}")
        print(f"  → {s['emotion']} (polarity: {s['polarity']})\n")
