# visualizer.py
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
import seaborn as sns
import re

def generate_wordcloud(articles, max_words=50):
    """
    Generate a word cloud from article titles + summaries.
    Returns a matplotlib figure.
    """
    text = " ".join(
        [a.get("title", "") + " " + a.get("summary", "") for a in articles]
    )
    # Remove URLs and numbers
    text = re.sub(r"http\S+|\d+", "", text)

    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color="white",
        max_words=max_words,
        colormap="viridis"
    ).generate(text)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    return fig


def generate_trend_chart(articles):
    """
    Generate a bar chart showing frequency of articles by date.
    Returns a matplotlib figure.
    """
    df = pd.DataFrame(articles)
    if "date" not in df or df["date"].isnull().all():
        return None

    df["date"] = df["date"].astype(str).str.strip()
    counts = df["date"].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x=counts.values, y=counts.index, ax=ax, palette="viridis")
    ax.set_title("📰 Articles by Date")
    ax.set_xlabel("Number of Articles")
    ax.set_ylabel("Date")
    return fig
