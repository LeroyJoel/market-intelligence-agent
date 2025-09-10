# 🌍 Market Intelligence Agent Crew

## 🚀 Overview
The **Market Intelligence Agent Crew** is an AI-powered system that automates the collection, analysis, visualization, and reporting of real-time market insights.  
It leverages CrewAI, Streamlit, and custom web scraping to provide decision-makers with **business-ready intelligence reports**.

---

## 🧩 Problem
In today’s fast-changing world:
- Companies and startups face **information overload** from endless news, blogs, and press releases.  
- Analysts spend hours **scraping the web manually** and summarizing trends.  
- Decision-makers often lack **real-time insights** into competitor moves, risks, and opportunities.

This creates a gap: **How can we quickly gather, analyze, and present market insights in a structured, actionable way?**

---

## 💡 Solution
The **Market Intelligence Agent Crew** solves this by automating the entire intelligence pipeline:

1. **Web Scraping Agent**  
   - Collects the latest 20–30 relevant news articles with titles, summaries, dates, and links.  

2. **Trend Analyst Agent**  
   - Extracts **key trends**, competitor moves, risks, and opportunities from the articles.  

3. **Visualization Expert Agent**  
   - Creates **visuals** like word clouds and trend charts to highlight insights clearly.  

4. **Insights Reporter Agent**  
   - Generates a structured **Market Intelligence Report** in Markdown, with sections:
     - Market Overview  
     - Key Trends  
     - Competitor Highlights  
     - Risks & Opportunities  
     - Recommendations  
     - References (with links to scraped articles)  

5. **Streamlit App**  
   - Lets users input a topic/industry (e.g., *“AI startups in Africa”*).  
   - Displays scraped articles, analysis, visuals, and a downloadable report (Markdown/PDF).  

---

## 🖥️ Demo Flow
1. Enter a topic:  
   `Renewable energy investments in Africa`  
2. The app scrapes **live news** and shows article summaries.  
3. Agents analyze trends and competitors.  
4. Visuals (Word Cloud + Trend Chart) are generated.  
5. A structured intelligence report is displayed and downloadable.  

---

## 📊 Example Visuals
- **Figure 1:** Word Cloud of frequent terms in articles.  
- **Figure 2:** Trend chart showing article frequency by date.  

---

## ⚙️ Tech Stack
- **CrewAI** → Multi-agent orchestration.  
- **Streamlit** → Interactive web interface.  
- **BeautifulSoup + Requests** → Web scraping.  
- **Seaborn + Matplotlib + WordCloud** → Visualizations.  
- **ReportLab** → PDF export.  

---

## 📦 Setup
```bash
git clone <your-repo>
cd market-intelligence-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate   # (Windows: venv\Scripts\activate)

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

# Install dependencies
pip install -r requirements.txt


(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/market_inteligence_agent/config/agents.yaml` to define your agents
- Modify `src/market_inteligence_agent/config/tasks.yaml` to define your tasks
- Modify `src/market_inteligence_agent/crew.py` to add your own logic, tools and specific args
- Modify `src/market_inteligence_agent/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the market_inteligence_agent Crew, assembling the agents and assigning them tasks as defined in your configuration.

# Run Streamlit app
streamlit run app.py

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

