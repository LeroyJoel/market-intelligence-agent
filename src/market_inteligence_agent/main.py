#!/usr/bin/env python
import sys
import warnings
import os

from datetime import datetime
from scraper import scrape_news

# Add the current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run_with_topic(crew_file: str, topic: str):
    """
    Run the crew with a specific topic and scraped articles.
    """
    print(f"🚀 Starting market intelligence analysis for: {topic}")
    
    try:
        # Try multiple import strategies
        try:
            from market_intelligence_agent.crew import MarketInteligenceAgent
            print("✅ Imported from market_intelligence_agent.crew")
        except ImportError:
            try:
                from crew import MarketInteligenceAgent
                print("✅ Imported from crew (local)")
            except ImportError:
                # If crew.py is in the same directory, import directly
                import importlib.util
                crew_path = os.path.join(current_dir, 'crew.py')
                if os.path.exists(crew_path):
                    spec = importlib.util.spec_from_file_location("crew", crew_path)
                    crew_module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(crew_module)
                    MarketInteligenceAgent = crew_module.MarketInteligenceAgent
                    print("✅ Imported crew.py directly")
                else:
                    raise ImportError("Could not find MarketInteligenceAgent class")
        
        # Scrape latest articles for the topic
        print("📰 Scraping latest articles...")
        articles = scrape_news(topic, max_articles=20)
        print(f"✅ Successfully scraped {len(articles) if articles else 0} articles")

        # Prepare inputs for the crew
        inputs = {
            "topic": topic,
            "articles": articles,
            "current_year": str(datetime.now().year)
        }

        print("🤖 Initializing AI agents...")
        agent = MarketInteligenceAgent()
        
        print("⚡ Running market intelligence analysis...")
        crew = agent.crew()
        
        # Run the crew and get results
        result = crew.kickoff(inputs=inputs)
        
        print("✅ Analysis complete!")
        
        # Extract the actual report text
        if hasattr(result, 'raw'):
            return result.raw
        elif hasattr(result, 'result'):
            return result.result  
        elif isinstance(result, str):
            return result
        else:
            return str(result)
            
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print(f"Current directory: {current_dir}")
        print(f"Files in directory: {os.listdir(current_dir)}")
        
        return f"""# Import Error - Market Intelligence Report

**Error**: Could not import the MarketIntelligenceAgent module.

**Issue**: {str(e)}

**Current Directory**: {current_dir}

**Available Files**: {', '.join(os.listdir(current_dir))}

**Solutions**:
1. Make sure `crew.py` exists in the current directory
2. OR create proper `market_intelligence_agent` package structure
3. OR move files to correct locations

**Topic requested**: {topic}
"""
        
    except Exception as e:
        print(f"❌ Analysis Error: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # Return error information instead of crashing
        articles_info = f"Successfully scraped {len(articles)} articles" if 'articles' in locals() and articles else "Article scraping failed"
        
        return f"""# Market Intelligence Report - Analysis Error

**Topic**: {topic}
**Status**: ❌ Error occurred during analysis

## Error Details
{str(e)}

## What We Know
- {articles_info}
- Crew initialization: {'✅ Success' if 'agent' in locals() else '❌ Failed'}

## Troubleshooting
1. Check that all dependencies are installed: `pip install crewai streamlit requests beautifulsoup4`
2. Ensure proper directory structure exists
3. Verify configuration files are in place
4. Check console output for detailed error messages

**Time**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""


# Add the other functions for completeness
def run():
    return run_with_topic("crew.yaml", "AI LLMs")

def train():
    pass

def replay():
    pass

def test():
    pass

if __name__ == "__main__":
    # Quick test
    print("🧪 Testing market intelligence system...")
    result = run_with_topic("crew.yaml", "Artificial Intelligence trends 2024")
    print("📊 Test result preview:")
    print(result[:500] + "..." if len(str(result)) > 500 else result)