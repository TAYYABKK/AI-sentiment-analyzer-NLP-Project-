import nltk
from textblob import TextBlob
import datetime

# Download necessary NLTK data
nltk.download('punkt', quiet=True)

class TextEngine:
    def __init__(self, text):
        self.text = text
        self.blob = TextBlob(text)

    def get_analysis(self):
        sentiment = self.blob.sentiment.polarity
        subjectivity = self.blob.sentiment.subjectivity
        words = len(self.blob.words)
        sentences = len(self.blob.sentences)
        
        # Professional Classification
        if sentiment > 0.5: status = "Strongly Positive "
        elif sentiment > 0: status = "Positive "
        elif sentiment < -0.5: status = "Strongly Negative "
        elif sentiment < 0: status = "Negative "
        else: status = "Neutral "

        return {
            "status": status,
            "score": round(sentiment, 2),
            "subjectivity": f"{round(subjectivity * 100)}%",
            "word_count": words,
            "est_reading_time": f"{max(1, words // 200)} min"
        }

    def run(self):
        print("="*40)
        print(f"       AI TEXT ANALYZER v1.0")
        print("="*40)
        report = self.get_analysis()
        
        for key, value in report.items():
            print(f"[*] {key.replace('_', ' ').title()}: {value}")
        
        print("-" * 40)
        print(f"Processed at: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")

if __name__ == "__main__":
    raw_data = input("Enter Text/Feedback to Analyze: ")
    if raw_data:
        engine = TextEngine(raw_data)
        engine.run()