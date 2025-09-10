#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from market_inteligence_agent.crew import MarketInteligenceAgent
from scraper import scrape_news

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'AI LLMs',
        'current_year': str(datetime.now().year)
    }
    
    try:
        MarketInteligenceAgent().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

# scrape news for a specific topic and run the crew with those articles
def run_with_topic(crew_file: str, topic: str):
    """
    Run the crew with a specific topic and scraped articles.
    """
    # Scrape latest articles for the topic
    articles = scrape_news(topic, max_articles=20)

    inputs = {
        "topic": topic,
        "articles": articles,
        "current_year": str(datetime.now().year)
    }

    try:
        result = MarketInteligenceAgent(config=crew_file).crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with topic '{topic}': {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        MarketInteligenceAgent().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        MarketInteligenceAgent().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    
    try:
        MarketInteligenceAgent().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
