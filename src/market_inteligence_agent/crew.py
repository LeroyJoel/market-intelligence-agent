from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

# Defining the MarketInteligenceAgent crew
@CrewBase
class MarketInteligenceAgent():
    """MarketInteligenceAgent crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def web_scraper(self) -> Agent:
        return Agent(
            config=self.agents_config['web_scraper'], # type: ignore[index]
            verbose=True
        )

    @agent
    def trend_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['trend_analyst'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def visualization_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['visualization_expert'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def insights_reporter(self) -> Agent:
        return Agent(
            config=self.agents_config['insights_reporter'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def scrape_web_task(self) -> Task:
        return Task(
            config=self.tasks_config['scrape_web_task'], # type: ignore[index]
        )
    
    @task
    def analyze_trends_task(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_trends_task'], # type: ignore[index]
        )
    
    @task
    def create_visualizations_task(self) -> Task:
        return Task(
            config=self.tasks_config['create_visualizations_task'], # type: ignore[index]
        )

    @task
    def generate_report_task(self) -> Task:
        return Task(
            config=self.tasks_config['generate_report_task'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MarketInteligenceAgent crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
