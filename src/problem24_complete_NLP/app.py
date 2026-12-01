
import streamlit as st
import pandas as pd
import nltk
import spacy

from nltk.sentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer

# Download VADER lexicon
nltk.download("vader_lexicon", quiet=True)

# Load NLP models
nlp = spacy.load("en_core_web_sm")
sia = SentimentIntensityAnalyzer()

# Page configuration
st.set_page_config(
    page_title="Customer Review NLP Analyzer",
    page_icon="🔍",
    layout="wide"
)

st.title("Customer Review NLP Analyzer")
st.write(
    "Analyze customer reviews using sentiment analysis, "
    "keyword extraction, and named entity recognition."
)

# Customer review input
review = st.text_area(
    "Enter a customer review:",
    placeholder="Example: I had a wonderful experience at Amazon..."
)

def analyze_sentiment(text):
    scores = sia.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, scores


def extract_keywords(text, top_n=5):
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform([text])

    scores = matrix.toarray()[0]
    words = vectorizer.get_feature_names_out()

    results = sorted(
        zip(words, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [word for word, score in results[:top_n]]


def extract_entities(text):
    doc = nlp(text)

    entities = []

    for ent in doc.ents:
        entities.append({
            "Entity": ent.text,
            "Entity Type": ent.label_
        })

    return entities


# Analyze review
if st.button("Analyze Review"):

    if not review.strip():
        st.warning("Please enter a customer review.")

    else:
        sentiment, scores = analyze_sentiment(review)

        keywords = extract_keywords(review)

        entities = extract_entities(review)

        st.subheader("Analysis Results")

        # Sentiment
        st.markdown("### 1. Sentiment Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Sentiment", sentiment)

        with col2:
            st.metric(
                "Compound Score",
                round(scores["compound"], 3)
            )

        st.write("Detailed Sentiment Scores:")
        st.json(scores)

        # Keywords
        st.markdown("### 2. Important Keywords")

        if keywords:
            st.write(", ".join(keywords))
        else:
            st.write("No keywords identified.")

        # Named Entities
        st.markdown("### 3. Named Entity Recognition")

        if entities:
            entity_df = pd.DataFrame(entities)
            st.dataframe(
                entity_df,
                use_container_width=True
            )
        else:
            st.write("No named entities identified.")

        st.success("Review analysis completed!")
