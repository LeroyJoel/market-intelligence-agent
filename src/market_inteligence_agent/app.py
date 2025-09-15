# app.py
import sys, os
from dotenv import load_dotenv
import streamlit as st
from main import run_with_topic
from scraper import scrape_news
from visualizer import generate_wordcloud, generate_trend_chart
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Add the src directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.dirname(current_dir)
project_root = os.path.dirname(src_dir)

sys.path.insert(0, src_dir)
sys.path.insert(0, os.path.join(src_dir, 'customer_support_agent'))

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Market Intelligence Agent Crew", layout="wide")

st.title("🌍 Market Intelligence Agent Crew")

# --- Input Section ---
topic = st.text_input(
    "Enter a topic, company, or industry to analyze:",
    placeholder="e.g., Renewable energy investments in Africa"
)

if st.button("Run Market Intelligence"):
    if not topic.strip():
        st.warning("Please enter a topic before running analysis.")
    else:
        # --- Step 1: Scrape Articles ---
        with st.spinner("🔎 Scraping latest news articles..."):
            try:
                articles = scrape_news(topic, max_articles=20)
                st.write(f"DEBUG: Scraped {len(articles) if articles else 0} articles")
            except Exception as e:
                st.error(f"Error scraping articles: {str(e)}")
                articles = []

        if not articles or (isinstance(articles, list) and len(articles) > 0 and "error" in str(articles[0])):
            st.error("⚠️ Could not fetch articles. Please try another topic.")
            st.write("DEBUG: Articles content:", articles[:2] if articles else "No articles")
        else:
            # --- Show Articles First ---
            st.subheader("📰 Scraped Articles")
            try:
                articles_table = []
                for a in articles:
                    if isinstance(a, dict):
                        articles_table.append({
                            "Title": f"[{a.get('title', 'No Title')}]({a.get('url', '#')})",
                            "Date": a.get("date", "Unknown"),
                            "Summary": a.get("summary", "No summary available")[:200] + "..." if len(a.get("summary", "")) > 200 else a.get("summary", "No summary available"),
                        })
                    else:
                        st.write(f"DEBUG: Unexpected article format: {type(a)} - {a}")
                
                st.write(f"Fetched {len(articles)} recent articles for **{topic}**.")
                if articles_table:
                    st.dataframe(articles_table)
                else:
                    st.warning("No valid articles found to display")
            except Exception as e:
                st.error(f"Error displaying articles: {str(e)}")
                st.write("DEBUG: First few articles:", articles[:3] if articles else "None")

            # --- Step 2: Run Crew for Intelligence ---
            with st.spinner("🤖 Analyzing trends, competitors, and risks..."):
                try:
                    st.write("DEBUG: Starting crew analysis...")
                    insights = run_with_topic("crew.yaml", topic)
                    st.write(f"DEBUG: Insights type: {type(insights)}")
                    st.write(f"DEBUG: Insights preview: {str(insights)[:200]}...")
                except Exception as e:
                    st.error(f"Error running crew analysis: {str(e)}")
                    st.write("DEBUG: Full error details:", e)
                    insights = None

            if insights is None:
                st.error("❌ Failed to generate market intelligence report")
            else:
                st.success("✅ Market Intelligence Report Ready")

                # --- Display Report ---
                try:
                    if hasattr(insights, 'raw'):  # CrewAI result object
                        insights_text = insights.raw
                        st.markdown(insights_text, unsafe_allow_html=True)
                    elif isinstance(insights, str):
                        insights_text = insights
                        st.markdown(insights_text, unsafe_allow_html=True)
                    else:
                        insights_text = str(insights)
                        st.write(insights)
                        
                    st.write(f"DEBUG: Final insights_text length: {len(insights_text)}")
                except Exception as e:
                    st.error(f"Error displaying insights: {str(e)}")
                    insights_text = "Error processing insights"

                # --- Visualizations ---
                st.subheader("📊 Visualizations")

                # Word Cloud
                try:
                    wc_fig = generate_wordcloud(articles)
                    st.write("**Figure 1: Word Cloud of Frequent Terms**")
                    st.pyplot(wc_fig)
                except Exception as e:
                    st.warning(f"Could not generate word cloud: {e}")

                # Trend Chart
                try:
                    tc_fig = generate_trend_chart(articles)
                    if tc_fig:
                        st.write("**Figure 2: Articles by Date**")
                        st.pyplot(tc_fig)
                except Exception as e:
                    st.warning(f"Could not generate trend chart: {e}")

                # --- Download Report as Markdown ---
                if 'insights_text' in locals():
                    st.download_button(
                        label="⬇️ Download Report (Markdown)",
                        data=insights_text,
                        file_name="market_intelligence_report.md",
                        mime="text/markdown"
                    )

                    # --- Download Report as PDF ---
                    try:
                        buffer = BytesIO()
                        doc = SimpleDocTemplate(buffer)
                        styles = getSampleStyleSheet()
                        story = []

                        for line in insights_text.split("\n"):
                            if line.strip():
                                if line.startswith("## "):  # headings
                                    story.append(Paragraph(f"<b>{line}</b>", styles["Heading2"]))
                                elif line.startswith("- "):  # bullets
                                    story.append(Paragraph(line, styles["Normal"]))
                                else:
                                    story.append(Paragraph(line, styles["Normal"]))
                                story.append(Spacer(1, 10))

                        doc.build(story)
                        buffer.seek(0)

                        st.download_button(
                            label="⬇️ Download Report (PDF)",
                            data=buffer,
                            file_name="market_intelligence_report.pdf",
                            mime="application/pdf"
                        )
                    except Exception as e:
                        st.warning(f"Could not generate PDF: {e}")
                        
# --- Debug Info ---
with st.sidebar:
    st.subheader("Debug Info")
    st.write("Add debug information here if needed")