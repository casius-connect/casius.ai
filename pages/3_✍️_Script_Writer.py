import streamlit as st
import json
from pathlib import Path
from agents.script_writer import write_script
from agents.researcher import research_topic

st.set_page_config(page_title="Script Writer", page_icon="✍️", layout="wide")

# Header
st.title("✍️ Script Writer")
st.markdown("Generate TikTok scripts that match creator personas")

st.markdown("---")

# Input section
topic = st.text_input(
    "Script Topic",
    placeholder="e.g., Explaining RAG in AI, Latest AI news, How to use ChatGPT",
    help="What should the script be about?"
)

# Options
col1, col2 = st.columns(2)

with col1:
    st.subheader("🎭 Persona Matching")
    
    # Load available personas
    personas_dir = Path("personas")
    persona_options = ["None (Generic)"]
    
    if personas_dir.exists():
        persona_files = list(personas_dir.glob("*.json"))
        persona_options.extend([f.stem for f in sorted(persona_files)])
    
    selected_persona = st.selectbox(
        "Select Persona",
        persona_options,
        help="Match the style of this creator"
    )
    
    # Show persona info
    if selected_persona != "None (Generic)":
        persona_path = personas_dir / f"{selected_persona}.json"
        if persona_path.exists():
            with open(persona_path, 'r') as f:
                persona_data = json.load(f)
                with st.expander("👤 Persona Preview"):
                    st.markdown(f"**Role:** {persona_data.get('role', 'N/A')}")
                    st.markdown(f"**Tone:** {persona_data.get('style_guide', {}).get('tone', 'N/A')}")

with col2:
    st.subheader("🔍 Research Integration")
    
    do_research = st.checkbox(
        "Research topic first",
        help="Use AI to research the topic before writing the script"
    )
    
    # Check if there's recent research
    if 'last_research' in st.session_state:
        last = st.session_state['last_research']
        use_last = st.checkbox(
            f"Use recent research: '{last['topic'][:30]}...'",
            help="Use the last research you did"
        )
    else:
        use_last = False
        
    # Load saved research reports
    from utils.file_io import list_research_reports, load_research_report
    saved_reports = list_research_reports()
    
    use_saved = False
    selected_report = None
    
    if saved_reports:
        st.markdown("**Or choose saved report:**")
        selected_report_file = st.selectbox(
            "Select Saved Report",
            ["None"] + saved_reports,
            help="Choose a previously saved research report"
        )
        
        if selected_report_file != "None":
            use_saved = True
            selected_report = load_research_report(selected_report_file)
            st.info(f"📄 Loaded: {selected_report_file}")

# Info boxes
col1, col2, col3 = st.columns(3)
with col1:
    st.info("⏱️ Est. Time: ~30-60 seconds" if not do_research else "⏱️ Est. Time: ~60-90 seconds")
with col2:
    st.info("📝 Length: 45-60 seconds")
with col3:
    st.info("🎯 Optimized for TikTok")

# Generate button
if st.button("✨ Generate Script", type="primary", use_container_width=True):
    if not topic:
        st.error("⚠️ Please enter a script topic")
    else:
        research_summary = None
        
        # Handle research
        if use_last and 'last_research' in st.session_state:
            with st.spinner("📚 Loading recent research..."):
                research_summary = st.session_state['last_research']['summary']
                st.info(f"✅ Using research: '{st.session_state['last_research']['topic']}'")
        
        elif use_saved and selected_report:
            with st.spinner(f"📚 Loading saved report: {selected_report_file}..."):
                research_summary = selected_report
                st.info(f"✅ Using saved research: '{selected_report_file}'")
        
        elif do_research:
            with st.spinner(f"🔍 Researching '{topic}' first..."):
                try:
                    research_summary = research_topic(topic, max_articles=5)
                    st.success("✅ Research complete!")
                    
                    with st.expander("📄 View Research Summary"):
                        st.markdown(research_summary)
                except Exception as e:
                    st.warning(f"⚠️ Research failed: {e}. Proceeding without research.")
        
        # Generate script
        with st.spinner(f"✍️ Generating script for '{topic}'..."):
            try:
                # Determine persona
                persona_name = None if selected_persona == "None (Generic)" else selected_persona
                
                # Write script
                script = write_script(
                    topic=topic,
                    research_summary=research_summary,
                    persona=persona_name
                )
                
                # Success
                st.success(f"✅ Script generated successfully!")
                
                # Save to history
                if 'script_history' not in st.session_state:
                    st.session_state['script_history'] = []
                
                st.session_state['script_history'].insert(0, {
                    'topic': topic,
                    'script': script,
                    'persona': persona_name or 'Generic'
                })
                # Keep only last 10
                st.session_state['script_history'] = st.session_state['script_history'][:10]
                
                # Display results
                st.markdown("---")
                st.subheader("🎬 Your TikTok Script")
                
                # Script in a nice box
                st.markdown(f"""
                <div style="background-color: #f0f2f6; padding: 2rem; border-radius: 1rem; border-left: 4px solid #667eea;">
                    <pre style="white-space: pre-wrap; font-family: 'Courier New', monospace; font-size: 1.1rem; line-height: 1.6;">
{script}
                    </pre>
                </div>
                """, unsafe_allow_html=True)
                
                # Actions
                st.markdown("---")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.download_button(
                        label="📥 Download Script",
                        data=script,
                        file_name=f"{topic.replace(' ', '_')}_script.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                
                with col2:
                    if st.button("📋 Copy to Clipboard", use_container_width=True):
                        st.session_state['clipboard'] = script
                        st.success("Copied!")
                
                with col3:
                    if st.button("🔄 Generate Another", use_container_width=True):
                        st.rerun()
                
                # Metadata
                with st.expander("ℹ️ Generation Details"):
                    st.markdown(f"**Topic:** {topic}")
                    st.markdown(f"**Persona:** {persona_name or 'Generic'}")
                    st.markdown(f"**Research Used:** {'Yes' if research_summary else 'No'}")
                    
                    if research_summary:
                        st.markdown("**Research Summary:**")
                        st.markdown(research_summary[:300] + "...")
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)

# Recent Scripts Section
st.markdown("---")
st.header("📝 Recent Scripts")

if 'script_history' not in st.session_state:
    st.session_state['script_history'] = []

if st.session_state['script_history']:
    st.info(f"Found **{len(st.session_state['script_history'])}** recent scripts")
    
    for i, hist in enumerate(st.session_state['script_history'][:5]):
        with st.expander(f"📄 {hist['topic']}"):
            st.markdown(hist['script'])
            
            col1, col2 = st.columns([5, 1])
            with col2:
                if st.button("🗑️ Delete", key=f"del_script_{i}"):
                    st.session_state['script_history'].pop(i)
                    st.rerun()
else:
    st.info("No scripts generated yet. Create one above!")
