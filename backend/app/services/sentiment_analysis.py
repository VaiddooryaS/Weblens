"""
WebLens Sentiment Analysis Service.
Uses VADER and TextBlob for multi-layered sentiment extraction.
"""
import re
from typing import Dict, Any, List


class SentimentAnalysisService:
    """Analyzes text sentiment, tone, and business implications."""

    def __init__(self):
        self._vader = None
        self._blob_available = False
        self._initialize()

    def _initialize(self):
        """Lazy-initialize NLP tools."""
        try:
            from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
            self._vader = SentimentIntensityAnalyzer()
        except ImportError:
            pass

        try:
            from textblob import TextBlob
            self._blob_available = True
        except ImportError:
            pass

    def analyze(self, text: str) -> Dict[str, Any]:
        """Perform comprehensive sentiment analysis."""
        if not text or len(text.strip()) < 20:
            return self._empty_result()

        # Truncate for performance
        analysis_text = text[:5000]

        # VADER sentiment
        vader_scores = self._vader_analyze(analysis_text)

        # TextBlob sentiment
        blob_scores = self._textblob_analyze(analysis_text)

        # Combine scores
        polarity = (vader_scores.get("compound", 0) + blob_scores.get("polarity", 0)) / 2
        subjectivity = blob_scores.get("subjectivity", 0.5)

        # Classification
        label = self._classify_sentiment(polarity)
        confidence = abs(polarity)

        # Emotional tone
        tone = self._detect_tone(vader_scores, polarity, subjectivity)

        # Business interpretation
        business = self._business_interpretation(polarity, subjectivity, label)

        # Trust signal
        trust = self._trust_signal(polarity, subjectivity)

        # Persuasion level
        persuasion = self._persuasion_level(subjectivity, polarity)

        # Sentiment distribution across chunks
        distribution = self._sentiment_distribution(text)

        # Key phrases
        key_phrases = self._extract_key_phrases(text, polarity)

        # Generate insight
        insight = self._generate_insight(label, polarity, subjectivity, trust, tone)

        return {
            "polarity": round(polarity, 3),
            "subjectivity": round(subjectivity, 3),
            "sentiment_label": label,
            "confidence": round(confidence, 3),
            "emotional_tone": tone,
            "business_interpretation": business,
            "trust_signal": trust,
            "persuasion_level": persuasion,
            "sentiment_distribution": distribution,
            "key_phrases": key_phrases,
            "insight": insight,
        }

    def _vader_analyze(self, text: str) -> Dict[str, float]:
        """Analyze with VADER."""
        if not self._vader:
            return {"compound": 0, "pos": 0, "neg": 0, "neu": 1}
        try:
            return self._vader.polarity_scores(text)
        except Exception:
            return {"compound": 0, "pos": 0, "neg": 0, "neu": 1}

    def _textblob_analyze(self, text: str) -> Dict[str, float]:
        """Analyze with TextBlob."""
        if not self._blob_available:
            return {"polarity": 0, "subjectivity": 0.5}
        try:
            from textblob import TextBlob
            blob = TextBlob(text)
            return {
                "polarity": blob.sentiment.polarity,
                "subjectivity": blob.sentiment.subjectivity,
            }
        except Exception:
            return {"polarity": 0, "subjectivity": 0.5}

    def _classify_sentiment(self, polarity: float) -> str:
        """Classify polarity into sentiment label."""
        if polarity >= 0.3:
            return "Very Positive"
        elif polarity >= 0.1:
            return "Positive"
        elif polarity >= -0.1:
            return "Neutral"
        elif polarity >= -0.3:
            return "Negative"
        else:
            return "Very Negative"

    def _detect_tone(self, vader: Dict, polarity: float, subjectivity: float) -> str:
        """Detect the emotional tone of the content."""
        if polarity > 0.3 and subjectivity > 0.6:
            return "Enthusiastic & Promotional"
        elif polarity > 0.2 and subjectivity < 0.4:
            return "Confident & Authoritative"
        elif polarity > 0.1:
            return "Positive & Welcoming"
        elif polarity < -0.2:
            return "Critical or Cautionary"
        elif subjectivity > 0.6:
            return "Opinionated & Subjective"
        elif subjectivity < 0.3:
            return "Factual & Objective"
        else:
            return "Balanced & Informative"

    def _business_interpretation(
        self, polarity: float, subjectivity: float, label: str
    ) -> str:
        """Provide business-oriented interpretation of sentiment."""
        if polarity > 0.2:
            return (
                "The content projects a positive, trust-building tone — ideal for customer "
                "engagement, brand building, and conversion. Users are likely to feel welcomed "
                "and reassured."
            )
        elif polarity < -0.1:
            return (
                "The content has a negative or critical tone, which may deter visitors. "
                "Consider softening language if the goal is customer acquisition. However, "
                "if this is a review or news site, critical tone builds credibility."
            )
        else:
            return (
                "The content maintains a neutral, balanced tone — suitable for "
                "informational content, documentation, or news. This builds trust through "
                "objectivity."
            )

    def _trust_signal(self, polarity: float, subjectivity: float) -> str:
        """Assess the trust signal from sentiment."""
        if subjectivity < 0.3 and abs(polarity) < 0.3:
            return "High Trust — Factual and balanced"
        elif subjectivity < 0.5:
            return "Moderate Trust — Mix of fact and opinion"
        elif polarity > 0.3 and subjectivity > 0.6:
            return "Caution — Highly promotional"
        else:
            return "Neutral — Standard content tone"

    def _persuasion_level(self, subjectivity: float, polarity: float) -> str:
        """Assess how persuasive the content is."""
        score = subjectivity * 0.6 + abs(polarity) * 0.4
        if score > 0.6:
            return "High"
        elif score > 0.3:
            return "Medium"
        else:
            return "Low"

    def _sentiment_distribution(self, text: str) -> Dict[str, float]:
        """Analyze sentiment across text chunks."""
        if not self._vader:
            return {"positive": 33, "neutral": 34, "negative": 33}

        chunks = [text[i:i+500] for i in range(0, min(len(text), 3000), 500)]
        pos, neu, neg = 0, 0, 0

        for chunk in chunks:
            scores = self._vader.polarity_scores(chunk)
            pos += scores.get("pos", 0)
            neu += scores.get("neu", 0)
            neg += scores.get("neg", 0)

        total = max(pos + neu + neg, 0.01)
        return {
            "positive": round((pos / total) * 100, 1),
            "neutral": round((neu / total) * 100, 1),
            "negative": round((neg / total) * 100, 1),
        }

    def _extract_key_phrases(self, text: str, overall_polarity: float) -> List[Dict]:
        """Extract notable phrases with their sentiment."""
        sentences = re.split(r'[.!?]+', text[:3000])
        phrases = []

        for sent in sentences[:20]:
            sent = sent.strip()
            if len(sent) < 15 or len(sent) > 200:
                continue
            if self._vader:
                score = self._vader.polarity_scores(sent)
                compound = score["compound"]
                if abs(compound) > 0.3:
                    phrases.append({
                        "text": sent[:150],
                        "polarity": round(compound, 2),
                        "label": "Positive" if compound > 0 else "Negative",
                    })

        return sorted(phrases, key=lambda x: abs(x["polarity"]), reverse=True)[:8]

    def _generate_insight(
        self, label: str, polarity: float, subjectivity: float,
        trust: str, tone: str
    ) -> str:
        """Generate actionable insight about the sentiment."""
        parts = []

        parts.append(
            f"The website's content carries a {label.lower()} sentiment "
            f"(polarity: {polarity:.2f}) with {tone.lower()} tone."
        )

        if subjectivity > 0.6:
            parts.append(
                "High subjectivity suggests the content is persuasive or opinion-based. "
                "If you're a competitor, this is a signal they invest in brand voice."
            )
        elif subjectivity < 0.3:
            parts.append(
                "Low subjectivity indicates factual, data-driven content. This typically "
                "builds higher trust with educated audiences."
            )

        parts.append(
            f"Trust assessment: {trust}. "
            "Understanding a competitor's tone helps you differentiate your brand voice."
        )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "polarity": 0.0,
            "subjectivity": 0.0,
            "sentiment_label": "Unknown",
            "confidence": 0.0,
            "emotional_tone": "Unknown",
            "business_interpretation": "Insufficient content to analyze sentiment.",
            "trust_signal": "Unknown",
            "persuasion_level": "Unknown",
            "sentiment_distribution": {"positive": 0, "neutral": 100, "negative": 0},
            "key_phrases": [],
            "insight": "Not enough text content to perform sentiment analysis.",
        }
