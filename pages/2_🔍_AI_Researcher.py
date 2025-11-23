import streamlit as st
from agents.researcher import research_topic

st.set_page_config(page_title="AI Researcher", page_icon="🔍", layout="wide")

# Header
st.title("🔍 AI Researcher")
st.markdown("Research topics using Google's AI-powered web search")

st.markdown("---")

# Input section
col1, col2 = st.columns([3, 1])

with col1:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g., RAG in AI, Latest AI news, Gemini 2.0 features",
        help="Enter any topic you want to research"
    )

with col2:
    search_type = st.selectbox(
        "Search Type",
        options=["General", "News (Past Week)", "News (Past Month)"],
        help="Filter for recent news or general web results"
    )
    
    max_articles = st.select_slider(
        "Max Sources",
        options=[3, 5, 7, 10],
        value=5,
        help="Number of sources to find"
    )

# Info boxes
col1, col2, col3 = st.columns(3)
with col1:
    st.info("⏱️ Est. Time: ~30 seconds")
with col2:
    st.info("🌐 Uses Google Search")
with col3:
    st.info("📚 Real-time web results")

# Research button
if st.button("🔍 Research Topic", type="primary", use_container_width=True):
    if not topic:
        st.error("⚠️ Please enter a topic to research")
    else:
        with st.spinner(f"🔍 Researching '{topic}'..."):
            try:
                # Determine freshness
                freshness = None
                if "Week" in search_type:
                    freshness = "w1"
                elif "Month" in search_type:
                    freshness = "m1"
                
                # Run research
                summary = research_topic(topic, max_articles=max_articles, freshness=freshness)
                
                # Success
                st.success(f"✅ Research complete! Found insights about '{topic}'")
                
                # Display results
                st.markdown("---")
                st.subheader("📄 Research Summary")
                
                # Display the summary in a nice format
                st.markdown(summary)
                
                # Download button
                st.markdown("---")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.download_button(
                        label="📥 Download Summary",
                        data=summary,
                        file_name=f"{topic.replace(' ', '_')}_research.txt",
                        mime="text/plain"
                    )
                
                with col2:
                    # Copy to clipboard (via session state)
                    if st.button("📋 Copy to Clipboard"):
                        st.session_state['clipboard'] = summary
                        st.success("Copied!")
                
                # Save to session state for script writer
                st.session_state['last_research'] = {
                    'topic': topic,
                    'summary': summary
                }
                
                # Quick action
                st.info("💡 Tip: Use this research in the **Script Writer** to create content!")
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)

# Saved Reports Section
st.markdown("---")
st.header("📚 Saved Research Reports")

from utils.file_io import list_research_reports, load_research_report, delete_research_report

saved_reports = list_research_reports()

if saved_reports:
    st.info(f"Found **{len(saved_reports)}** saved reports")
    
    for report_file in saved_reports:
        with st.expander(f"📄 {report_file.replace('.txt', '').replace('_', ' ')}"):
            col1, col2 = st.columns([5, 1])
            
            with col1:
                content = load_research_report(report_file)
                st.markdown(content)
                
            with col2:
                if st.button("🗑️ Delete", key=f"del_{report_file}"):
                    if delete_research_report(report_file):
                        st.success("Deleted!")
                        st.rerun()
                    else:
                        st.error("Failed to delete")
else:
    st.info("No saved reports yet. Research a topic above to create one!")


