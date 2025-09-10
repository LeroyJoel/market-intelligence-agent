# app.py
import streamlit as st
from main import run_with_topic
from scraper import scrape_news
from visualizer import generate_wordcloud, generate_trend_chart
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from main import run_with_topic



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
        with st.spinner("🔎 Scraping latest news articles..."):
            articles = scrape_news(topic, max_articles=20)

        if not articles or "error" in articles[0]:
            st.error("❌ Could not fetch articles. Please try another topic.")
        else:
            # --- Show Articles First ---
            st.subheader("📰 Scraped Articles")
            articles_table = [
                {
                    "Title": f"[{a['title']}]({a['url']})",
                    "Date": a.get("date", "Unknown"),
                    "Summary": a.get("summary", "No summary available"),
                }
                for a in articles
            ]
            st.write(f"Fetched {len(articles)} recent articles for **{topic}**.")
            st.dataframe(articles_table)

            # --- Run Crew for Intelligence ---
            with st.spinner("🤖 Analyzing trends, competitors, and risks..."):
                insights = run_with_topic("crew.yaml", topic)

            st.success("✅ Market Intelligence Report Ready")

            # --- Display Report ---
            if isinstance(insights, str):
                st.markdown(insights, unsafe_allow_html=True)
                insights_text = insights
            else:
                st.write(insights)
                insights_text = str(insights)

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
            st.download_button(
                label="⬇️ Download Report (Markdown)",
                data=insights_text,
                file_name="market_intelligence_report.md",
                mime="text/markdown"
            )

            # --- Download Report as PDF ---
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
