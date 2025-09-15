# crew.py - Standalone version for your current setup
from crewai import Agent, Task, Crew, Process
import os

class MarketInteligenceAgent:
    """Simple MarketIntelligenceAgent that works without complex configuration"""
    
    def __init__(self, config=None):
        self.config = config
        
    def crew(self):
        """Creates the MarketIntelligenceAgent crew with simple configuration"""
        
        # Define agents with inline configuration
        trend_analyst = Agent(
            role="Market Trend Analyst",
            goal="Analyze scraped articles to identify market trends, competitor activities, and emerging opportunities",
            backstory="""You are a seasoned market analyst with over 10 years of experience in identifying market trends, 
                        analyzing competitor strategies, and spotting emerging opportunities. You have a keen eye for 
                        patterns and can distill complex information into actionable insights.""",
            verbose=True,
            allow_delegation=False
        )
        
        insights_reporter = Agent(
            role="Market Intelligence Reporter", 
            goal="Synthesize all analysis into a comprehensive, actionable market intelligence report",
            backstory="""You are an experienced business intelligence reporter who excels at synthesizing complex market 
                        data into clear, actionable reports. You have a talent for structuring information logically and 
                        presenting recommendations that drive strategic decision-making.""",
            verbose=True,
            allow_delegation=False
        )
        
        # Define tasks
        analyze_trends_task = Task(
            description="""
            Analyze the provided articles about {topic} to identify key market trends, competitor moves, and opportunities.
            
            Articles to analyze: {articles}
            
            Focus on:
            - Market trends and patterns
            - Competitor activities and strategies  
            - Emerging opportunities and threats
            - Key industry developments
            
            Provide insights that will inform strategic decision-making.
            """,
            expected_output="""
            A comprehensive analysis including:
            - Top 3-5 market trends with supporting evidence
            - Key competitor activities and their implications
            - 2-3 major opportunities or risks identified
            - Supporting quotes or data from the articles
            """,
            agent=trend_analyst
        )
        
        generate_report_task = Task(
            description="""
            Create a comprehensive market intelligence report for {topic} based on the trend analysis.
            
            Structure the report with these sections:
            - ## Executive Summary
            - ## Market Overview  
            - ## Key Trends
            - ## Competitor Landscape
            - ## Risks & Opportunities
            - ## Strategic Recommendations
            
            Make the report actionable and professional. Include specific insights from the analyzed articles.
            Reference that visualizations show word clouds and trend charts as Figure 1 and Figure 2.
            """,
            expected_output="""
            A complete markdown-formatted market intelligence report with:
            - Executive summary (2-3 paragraphs)
            - Detailed analysis in each section
            - Specific recommendations
            - Professional formatting
            - References to supporting data
            """,
            agent=insights_reporter,
            context=[analyze_trends_task]
        )
        
        # Create and return crew
        return Crew(
            agents=[trend_analyst, insights_reporter],
            tasks=[analyze_trends_task, generate_report_task], 
            process=Process.sequential,
            verbose=True
        )