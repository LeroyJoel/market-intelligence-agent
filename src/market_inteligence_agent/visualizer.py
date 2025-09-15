# visualizer.py
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
from datetime import datetime, timedelta
import re
from collections import Counter

def generate_wordcloud(articles):
    """
    Generate a word cloud from article titles and summaries.
    """
    try:
        # Combine all text from articles
        text = ""
        for article in articles:
            if isinstance(article, dict):
                text += " " + article.get('title', '')
                text += " " + article.get('summary', '')
        
        if not text.strip():
            return None
            
        # Clean the text
        text = re.sub(r'[^\w\s]', ' ', text.lower())
        text = re.sub(r'\s+', ' ', text)
        
        # Create word cloud
        wordcloud = WordCloud(
            width=800, 
            height=400, 
            background_color='white',
            colormap='viridis',
            max_words=100,
            relative_scaling=0.5,
            stopwords={'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'}
        ).generate(text)
        
        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title('Word Cloud of Frequent Terms', fontsize=16, fontweight='bold', pad=20)
        
        plt.tight_layout()
        return fig
        
    except Exception as e:
        print(f"Error generating word cloud: {e}")
        return None

def generate_trend_chart(articles):
    """
    Generate a trend chart showing article frequency over time.
    """
    try:
        if not articles or len(articles) == 0:
            return None
            
        # Extract dates and try to parse them
        dates = []
        for article in articles:
            if isinstance(article, dict):
                date_str = article.get('date', '')
                if date_str and date_str != 'Unknown':
                    # Try to extract date patterns
                    try:
                        # Look for various date formats
                        if 'ago' in date_str.lower():
                            # Handle "X hours ago", "X days ago" etc
                            if 'hour' in date_str.lower():
                                dates.append(datetime.now() - timedelta(hours=1))
                            elif 'day' in date_str.lower():
                                days_match = re.search(r'(\d+)', date_str)
                                days = int(days_match.group(1)) if days_match else 1
                                dates.append(datetime.now() - timedelta(days=days))
                            else:
                                dates.append(datetime.now() - timedelta(days=1))
                        else:
                            # Try to parse as regular date
                            dates.append(datetime.now() - timedelta(days=len(dates)))  # Fallback
                    except:
                        dates.append(datetime.now() - timedelta(days=len(dates)))  # Fallback
        
        if not dates:
            # Create dummy dates if no dates found
            dates = [datetime.now() - timedelta(days=i) for i in range(len(articles))]
        
        # Create DataFrame
        df = pd.DataFrame({'date': dates})
        df['date'] = pd.to_datetime(df['date'])
        
        # Group by date and count
        daily_counts = df.groupby(df['date'].dt.date).size().reset_index()
        daily_counts.columns = ['date', 'count']
        
        # Create the plot
        fig, ax = plt.subplots(figsize=(12, 6))
        
        if len(daily_counts) > 1:
            ax.plot(daily_counts['date'], daily_counts['count'], marker='o', linewidth=2, markersize=6)
            ax.fill_between(daily_counts['date'], daily_counts['count'], alpha=0.3)
        else:
            # Bar chart for single date
            ax.bar(daily_counts['date'], daily_counts['count'], alpha=0.7)
        
        ax.set_title('Articles by Date', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Date', fontsize=12)
        ax.set_ylabel('Number of Articles', fontsize=12)
        ax.grid(True, alpha=0.3)
        
        # Format x-axis
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        return fig
        
    except Exception as e:
        print(f"Error generating trend chart: {e}")
        return None

def generate_sentiment_chart(articles):
    """
    Generate a simple sentiment analysis chart (placeholder).
    """
    try:
        # Simple keyword-based sentiment (placeholder implementation)
        positive_words = ['growth', 'increase', 'success', 'profit', 'gain', 'rise', 'up', 'positive', 'good', 'excellent', 'strong']
        negative_words = ['decline', 'decrease', 'loss', 'fall', 'drop', 'negative', 'poor', 'weak', 'crisis', 'problem', 'issue']
        
        sentiments = []
        for article in articles:
            if isinstance(article, dict):
                text = (article.get('title', '') + ' ' + article.get('summary', '')).lower()
                pos_count = sum(1 for word in positive_words if word in text)
                neg_count = sum(1 for word in negative_words if word in text)
                
                if pos_count > neg_count:
                    sentiments.append('Positive')
                elif neg_count > pos_count:
                    sentiments.append('Negative')
                else:
                    sentiments.append('Neutral')
        
        # Count sentiments
        sentiment_counts = Counter(sentiments)
        
        # Create pie chart
        fig, ax = plt.subplots(figsize=(8, 8))
        colors = ['#2ecc71', '#e74c3c', '#95a5a6']  # Green, Red, Gray
        ax.pie(sentiment_counts.values(), labels=sentiment_counts.keys(), autopct='%1.1f%%', 
               colors=colors, startangle=90)
        ax.set_title('Sentiment Analysis of Articles', fontsize=16, fontweight='bold', pad=20)
        
        return fig
        
    except Exception as e:
        print(f"Error generating sentiment chart: {e}")
        return None