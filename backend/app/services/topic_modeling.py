"""
WebLens Topic Modeling Service.
Uses TF-IDF and NMF/LDA for topic extraction and content focus analysis.
"""
import re
from collections import Counter
from typing import Dict, Any, List


class TopicModelingService:
    """Extracts topics, keywords, and content focus from text."""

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
        "com", "www", "http", "https", "html", "css", "js",
    }

    # Topic labels based on keyword clusters
    TOPIC_LABELS = {
        "technology": ["software", "app", "digital", "tech", "code", "api", "cloud", "data"],
        "business": ["company", "business", "market", "revenue", "growth", "enterprise", "profit"],
        "marketing": ["marketing", "brand", "campaign", "audience", "traffic", "seo", "content"],
        "education": ["learn", "course", "education", "training", "tutorial", "guide", "student"],
        "health": ["health", "medical", "wellness", "fitness", "care", "patient", "treatment"],
        "finance": ["price", "payment", "financial", "invest", "money", "bank", "credit"],
        "e-commerce": ["product", "shop", "cart", "buy", "order", "shipping", "store"],
        "news": ["news", "article", "report", "press", "story", "update", "breaking"],
        "entertainment": ["video", "game", "music", "movie", "play", "stream", "watch"],
        "social": ["community", "social", "share", "connect", "network", "friend", "follow"],
    }

    def analyze(self, text: str) -> Dict[str, Any]:
        """Perform topic modeling and content focus analysis."""
        if not text or len(text.strip()) < 50:
            return self._empty_result()

        # Tokenize and filter
        words = self._tokenize(text)
        if len(words) < 20:
            return self._empty_result()

        try:
            topics = self._extract_topics_sklearn(text)
        except Exception:
            topics = self._extract_topics_fallback(words)

        # Build keyword cloud
        keyword_cloud = self._build_keyword_cloud(words)

        # Determine dominant topic
        dominant_topic = topics[0]["label"] if topics else "General"

        # Content focus
        content_focus = self._determine_content_focus(words, topics)

        # Topic diversity
        diversity = self._calculate_diversity(topics)

        # Insight
        insight = self._generate_insight(topics, dominant_topic, content_focus, diversity)

        return {
            "topics": topics,
            "dominant_topic": dominant_topic,
            "content_focus": content_focus,
            "topic_diversity": round(diversity, 2),
            "keyword_cloud": keyword_cloud,
            "insight": insight,
        }

    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text, filter stop words and short words."""
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        return [w for w in words if w not in self.STOP_WORDS]

    def _extract_topics_sklearn(self, text: str) -> List[Dict]:
        """Extract topics using sklearn TF-IDF + NMF."""
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.decomposition import NMF

        # Split into pseudo-documents
        sentences = re.split(r'[.!?\n]+', text)
        docs = []
        chunk = []
        for s in sentences:
            chunk.append(s)
            if len(chunk) >= 3:
                docs.append(" ".join(chunk))
                chunk = []
        if chunk:
            docs.append(" ".join(chunk))

        if len(docs) < 2:
            docs = [text[:len(text)//2], text[len(text)//2:]]

        n_topics = min(5, max(2, len(docs) // 3))

        vectorizer = TfidfVectorizer(
            max_features=200,
            stop_words="english",
            min_df=1,
            max_df=0.95,
        )
        tfidf = vectorizer.fit_transform(docs)
        feature_names = vectorizer.get_feature_names_out()

        nmf = NMF(n_components=n_topics, random_state=42, max_iter=200)
        nmf.fit(tfidf)

        topics = []
        for idx, topic_vec in enumerate(nmf.components_):
            top_indices = topic_vec.argsort()[-8:][::-1]
            keywords = [str(feature_names[i]) for i in top_indices if topic_vec[i] > 0.01]

            if not keywords:
                continue

            label = self._label_topic(keywords)
            weight = float(topic_vec[top_indices[0]]) if len(top_indices) > 0 else 0
            coherence = min(weight / max(topic_vec.max(), 0.01), 1.0)

            topics.append({
                "topic_id": idx + 1,
                "label": label,
                "keywords": keywords[:8],
                "weight": round(weight, 3),
                "coherence": round(coherence, 2),
            })

        return sorted(topics, key=lambda t: t["weight"], reverse=True)

    def _extract_topics_fallback(self, words: List[str]) -> List[Dict]:
        """Fallback topic extraction using word frequency clustering."""
        freq = Counter(words)
        top_words = freq.most_common(40)

        # Group into pseudo-topics
        topics = []
        used_words = set()
        topic_id = 1

        for category, category_words in self.TOPIC_LABELS.items():
            matching = [w for w, c in top_words if w in category_words and w not in used_words]
            related = [w for w, c in top_words[:20] if w not in used_words and w not in matching][:4]

            if matching:
                keywords = matching + related[:max(0, 6 - len(matching))]
                weight = sum(freq[w] for w in matching) / max(sum(freq[w] for w, _ in top_words[:10]), 1)
                topics.append({
                    "topic_id": topic_id,
                    "label": category.title(),
                    "keywords": keywords,
                    "weight": round(weight, 3),
                    "coherence": round(min(weight * 2, 1.0), 2),
                })
                used_words.update(keywords)
                topic_id += 1

        if not topics:
            # Create generic topics from frequent words
            chunks = [top_words[i:i+5] for i in range(0, min(20, len(top_words)), 5)]
            for i, chunk in enumerate(chunks[:4]):
                keywords = [w for w, c in chunk]
                label = self._label_topic(keywords)
                topics.append({
                    "topic_id": i + 1,
                    "label": label,
                    "keywords": keywords,
                    "weight": round(1.0 / (i + 1), 3),
                    "coherence": round(0.7 - i * 0.1, 2),
                })

        return sorted(topics, key=lambda t: t["weight"], reverse=True)[:5]

    def _label_topic(self, keywords: List[str]) -> str:
        """Auto-label a topic based on its keywords."""
        best_label = "General"
        best_score = 0

        for label, label_words in self.TOPIC_LABELS.items():
            score = sum(1 for k in keywords if k in label_words)
            if score > best_score:
                best_score = score
                best_label = label.title()

        if best_score == 0 and keywords:
            best_label = keywords[0].title() + " & Related"

        return best_label

    def _build_keyword_cloud(self, words: List[str]) -> List[Dict[str, Any]]:
        """Build keyword cloud data with word frequencies."""
        freq = Counter(words)
        max_freq = max(freq.values()) if freq else 1
        return [
            {"word": word, "count": count, "weight": round(count / max_freq, 2)}
            for word, count in freq.most_common(30)
        ]

    def _determine_content_focus(self, words: List[str], topics: List[Dict]) -> str:
        """Determine the overall content focus."""
        if not topics:
            return "General"

        if len(topics) == 1:
            return f"Focused: {topics[0]['label']}"

        top_topic = topics[0]["label"]
        if topics[0].get("weight", 0) > 0.5:
            return f"Strongly Focused: {top_topic}"
        elif len(topics) >= 3:
            return f"Diverse: {top_topic} + {len(topics) - 1} others"
        else:
            return f"Mixed: {top_topic} & {topics[1]['label']}"

    def _calculate_diversity(self, topics: List[Dict]) -> float:
        """Calculate topic diversity score (0-1)."""
        if len(topics) <= 1:
            return 0.0
        weights = [t.get("weight", 0) for t in topics]
        if sum(weights) == 0:
            return 0.0
        # Normalized entropy
        total = sum(weights)
        probs = [w / total for w in weights if w > 0]
        import math
        entropy = -sum(p * math.log2(p) for p in probs)
        max_entropy = math.log2(len(probs)) if len(probs) > 1 else 1
        return entropy / max_entropy if max_entropy > 0 else 0

    def _generate_insight(
        self, topics: List[Dict], dominant: str,
        focus: str, diversity: float
    ) -> str:
        """Generate actionable insight about topics."""
        parts = []

        if topics:
            parts.append(
                f"The website's content primarily revolves around '{dominant}'. "
            )

            if diversity > 0.7:
                parts.append(
                    "Content spans multiple topics, suggesting a portal or multi-purpose site. "
                    "Competitors can identify which topic areas to target or avoid."
                )
            elif diversity > 0.3:
                parts.append(
                    "Moderate topic diversity indicates focused expertise with some breadth. "
                    "This is typical of established industry players."
                )
            else:
                parts.append(
                    "Narrow topic focus suggests specialized expertise. "
                    "This builds strong topical authority for SEO."
                )

            if len(topics) >= 2:
                keywords = topics[0].get("keywords", [])[:3]
                parts.append(
                    f"Key terms include: {', '.join(keywords)}. "
                    "Use these to understand their SEO keyword strategy."
                )
        else:
            parts.append("Unable to extract clear topics from this content.")

        return " ".join(parts)

    def _empty_result(self) -> Dict[str, Any]:
        return {
            "topics": [],
            "dominant_topic": "Unknown",
            "content_focus": "Insufficient Content",
            "topic_diversity": 0.0,
            "keyword_cloud": [],
            "insight": "Not enough textual content to perform topic modeling.",
        }
