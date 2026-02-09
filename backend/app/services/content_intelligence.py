"""
WebLens Content Intelligence Service.
Analyzes text content for readability, vocabulary, and depth metrics.
"""
import re
import math
from collections import Counter
from typing import Dict, Any, List
from bs4 import BeautifulSoup


class ContentIntelligenceService:
    """Analyzes textual content quality and readability."""

    # Common English stop words for filtering
    STOP_WORDS = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
        "of", "with", "by", "is", "was", "are", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "could",
        "should", "may", "might", "shall", "can", "this", "that", "these",
        "those", "i", "you", "he", "she", "it", "we", "they", "me", "him",
        "her", "us", "them", "my", "your", "his", "its", "our", "their",
        "what", "which", "who", "whom", "where", "when", "why", "how",
        "all", "each", "every", "both", "few", "more", "most", "other",
        "some", "such", "no", "not", "only", "own", "same", "so", "than",
        "too", "very", "just", "if", "about", "up", "out", "from", "as",
        "into", "through", "during", "before", "after", "above", "below",
        "between", "under", "again", "then", "once", "here", "there",
        "also", "new", "get", "one", "two", "like", "use", "make",
    }

    def analyze(self, text: str, soup: BeautifulSoup = None) -> Dict[str, Any]:
        """Perform comprehensive content intelligence analysis."""
        if not text or len(text.strip()) < 10:
            return self._empty_result()

        words = self._tokenize(text)
        sentences = self._split_sentences(text)
        paragraphs = self._count_paragraphs(text, soup)
        syllable_counts = [self._count_syllables(w) for w in words]

        word_count = len(words)
        sentence_count = max(len(sentences), 1)
        paragraph_count = max(paragraphs, 1)

        avg_sentence_length = word_count / sentence_count
        avg_word_length = sum(len(w) for w in words) / max(word_count, 1)
        total_syllables = sum(syllable_counts)

        # Flesch Reading Ease
        flesch_re = self._flesch_reading_ease(word_count, sentence_count, total_syllables)
        # Flesch-Kincaid Grade Level
        fk_grade = self._flesch_kincaid_grade(word_count, sentence_count, total_syllables)
        # Gunning Fog Index
        complex_words = sum(1 for s in syllable_counts if s >= 3)
        fog_index = self._gunning_fog(word_count, sentence_count, complex_words)

        # Vocabulary richness (type-token ratio)
        unique_words = set(w.lower() for w in words)
        vocabulary_richness = len(unique_words) / max(word_count, 1)

        # Reading time (avg 238 words/min)
        reading_time = word_count / 238

        # Reading difficulty label
        difficulty = self._reading_difficulty_label(flesch_re)

        # SEO depth score
        seo_depth = self._calculate_seo_depth(word_count, soup)

        # Content quality composite score
        quality_score = self._content_quality_score(
            word_count, vocabulary_richness, avg_sentence_length, flesch_re, seo_depth
        )

        # Top words (excluding stop words)
        meaningful_words = [
            w.lower() for w in words
            if w.lower() not in self.STOP_WORDS and len(w) > 2
        ]
        word_freq = Counter(meaningful_words).most_common(20)
        top_words = [{"word": w, "count": c} for w, c in word_freq]

        # Content summary
        summary = self._generate_summary(sentences, word_count)

        # Language detection hint
        language = self._detect_language_hint(text)

        # Generate insight
        insight = self._generate_insight(
            word_count, difficulty, quality_score, reading_time, vocabulary_richness
        )

        return {
            "word_count": word_count,
            "sentence_count": sentence_count,
            "paragraph_count": paragraph_count,
            "avg_sentence_length": round(avg_sentence_length, 1),
            "avg_word_length": round(avg_word_length, 1),
            "vocabulary_richness": round(vocabulary_richness, 3),
            "reading_difficulty": difficulty,
            "flesch_reading_ease": round(flesch_re, 1),
            "flesch_kincaid_grade": round(fk_grade, 1),
            "gunning_fog_index": round(fog_index, 1),
            "estimated_reading_time_min": round(reading_time, 1),
            "seo_depth_score": round(seo_depth, 1),
            "content_quality_score": round(quality_score, 1),
            "language_detected": language,
            "top_words": top_words,
            "content_summary": summary,
            "insight": insight,
        }

    def _tokenize(self, text: str) -> List[str]:
        """Split text into words."""
        return re.findall(r"\b[a-zA-Z']+\b", text)

    def _split_sentences(self, text: str) -> List[str]:
        """Split text into sentences."""
        sentences = re.split(r'[.!?]+\s+', text)
        return [s.strip() for s in sentences if len(s.strip()) > 5]

    def _count_paragraphs(self, text: str, soup: BeautifulSoup = None) -> int:
        """Count paragraphs."""
        if soup:
            return max(len(soup.find_all("p")), 1)
        return max(len(text.split("\n\n")), 1)

    def _count_syllables(self, word: str) -> int:
        """Estimate syllable count for a word."""
        word = word.lower().strip()
        if len(word) <= 3:
            return 1
        # Remove trailing 'e'
        word = re.sub(r'e$', '', word)
        vowels = re.findall(r'[aeiouy]+', word)
        count = max(len(vowels), 1)
        return count

    def _flesch_reading_ease(self, words: int, sentences: int, syllables: int) -> float:
        """Calculate Flesch Reading Ease score (0-100)."""
        if words == 0 or sentences == 0:
            return 0.0
        return 206.835 - 1.015 * (words / sentences) - 84.6 * (syllables / words)

    def _flesch_kincaid_grade(self, words: int, sentences: int, syllables: int) -> float:
        """Calculate Flesch-Kincaid Grade Level."""
        if words == 0 or sentences == 0:
            return 0.0
        return 0.39 * (words / sentences) + 11.8 * (syllables / words) - 15.59

    def _gunning_fog(self, words: int, sentences: int, complex_words: int) -> float:
        """Calculate Gunning Fog Index."""
        if words == 0 or sentences == 0:
            return 0.0
        return 0.4 * ((words / sentences) + 100 * (complex_words / words))

    def _reading_difficulty_label(self, flesch_score: float) -> str:
        """Convert Flesch score to human-readable difficulty."""
        if flesch_score >= 90:
            return "Very Easy"
        elif flesch_score >= 80:
            return "Easy"
        elif flesch_score >= 70:
            return "Fairly Easy"
        elif flesch_score >= 60:
            return "Standard"
        elif flesch_score >= 50:
            return "Fairly Difficult"
        elif flesch_score >= 30:
            return "Difficult"
        else:
            return "Very Difficult"

    def _calculate_seo_depth(self, word_count: int, soup: BeautifulSoup = None) -> float:
        """Calculate SEO content depth score (0-100)."""
        score = 0.0
        # Word count factor (300+ is minimal, 1500+ is deep)
        if word_count >= 1500:
            score += 40
        elif word_count >= 800:
            score += 30
        elif word_count >= 300:
            score += 20
        else:
            score += 5

        if soup:
            # Heading usage
            headings = soup.find_all(["h1", "h2", "h3", "h4"])
            if len(headings) >= 3:
                score += 20
            elif len(headings) >= 1:
                score += 10

            # Image usage
            images = soup.find_all("img")
            if len(images) >= 3:
                score += 15
            elif len(images) >= 1:
                score += 8

            # Link diversity
            links = soup.find_all("a", href=True)
            if len(links) >= 10:
                score += 15
            elif len(links) >= 3:
                score += 8

            # Meta presence
            if soup.find("meta", {"name": "description"}):
                score += 10

        return min(score, 100)

    def _content_quality_score(
        self, word_count: int, vocab_richness: float,
        avg_sent_len: float, flesch: float, seo_depth: float
    ) -> float:
        """Compute composite content quality score (0-100)."""
        score = 0.0
        # Depth (word count)
        score += min(word_count / 50, 25)
        # Vocabulary diversity
        score += vocab_richness * 25
        # Readability (prefer 50-70 Flesch)
        if 40 <= flesch <= 80:
            score += 25
        elif 20 <= flesch <= 90:
            score += 15
        else:
            score += 5
        # SEO depth contribution
        score += seo_depth * 0.25
        return min(round(score, 1), 100)

    def _generate_summary(self, sentences: List[str], word_count: int) -> str:
        """Generate a brief content summary."""
        if not sentences:
            return "No meaningful content detected."
        first_sentences = sentences[:3]
        summary = ". ".join(s[:150] for s in first_sentences)
        if len(summary) > 300:
            summary = summary[:297] + "..."
        return summary

    def _detect_language_hint(self, text: str) -> str:
        """Simple heuristic-based language detection."""
        # Check for common language indicators
        text_lower = text[:1000].lower()
        if any(w in text_lower for w in ["the", "and", "is", "for", "with"]):
            return "English"
        elif any(w in text_lower for w in ["der", "die", "das", "und", "ist"]):
            return "German"
        elif any(w in text_lower for w in ["le", "la", "les", "des", "est"]):
            return "French"
        elif any(w in text_lower for w in ["el", "la", "los", "las", "es"]):
            return "Spanish"
        return "Unknown"

    def _generate_insight(
        self, word_count: int, difficulty: str, quality: float,
        reading_time: float, vocab_richness: float
    ) -> str:
        """Generate actionable insight text."""
        parts = []

        if word_count < 300:
            parts.append(
                "This page has thin content. Search engines prefer pages with 300+ words "
                "for better ranking potential."
            )
        elif word_count > 2000:
            parts.append(
                "This page has deep, comprehensive content — a strong signal for SEO authority "
                "and user engagement."
            )
        else:
            parts.append(
                f"With {word_count} words, this page has moderate content depth, suitable for "
                "informational queries."
            )

        if quality >= 70:
            parts.append("Content quality is high — well-structured and readable.")
        elif quality >= 40:
            parts.append("Content quality is average. Improving structure and readability could boost engagement.")
        else:
            parts.append("Content quality needs improvement. Focus on better organization and depth.")

        parts.append(
            f"Estimated reading time is {reading_time:.0f} min, "
            f"with {difficulty.lower()} readability."
        )

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        """Return an empty result for pages with no content."""
        return {
            "word_count": 0,
            "sentence_count": 0,
            "paragraph_count": 0,
            "avg_sentence_length": 0.0,
            "avg_word_length": 0.0,
            "vocabulary_richness": 0.0,
            "reading_difficulty": "Unknown",
            "flesch_reading_ease": 0.0,
            "flesch_kincaid_grade": 0.0,
            "gunning_fog_index": 0.0,
            "estimated_reading_time_min": 0.0,
            "seo_depth_score": 0.0,
            "content_quality_score": 0.0,
            "language_detected": "Unknown",
            "top_words": [],
            "content_summary": "No content to analyze.",
            "insight": "This page appears to have no textual content to analyze.",
        }
