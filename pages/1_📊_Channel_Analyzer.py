import streamlit as st
import json
from agents.channel_analyzer import analyze_channel
from pathlib import Path

st.set_page_config(page_title="Channel Analyzer", page_icon="📊", layout="wide")

# Header
st.title("📊 Channel Analyzer")
st.markdown("Analyze TikTok channels and generate detailed creator personas")

st.markdown("---")

# Input section
col1, col2 = st.columns([2, 1])

with col1:
    username = st.text_input(
        "TikTok Username",
        placeholder="e.g., fireship_dev",
        help="Enter the TikTok username without @"
    )

with col2:
    video_limit = st.slider(
        "Videos to Analyze",
        min_value=3,
        max_value=20,
        value=10,
        help="More videos = more accurate persona, but slower"
    )

# Info boxes
col1, col2, col3 = st.columns(3)
with col1:
    st.info("⏱️ Est. Time: ~2-3 min per video")
with col2:
    st.info("🎥 Uses Gemini multimodal AI")
with col3:
    st.info("💾 Saves to personas/ folder")

# Analyze button
if st.button("🚀 Analyze Channel", type="primary", use_container_width=True):
    if not username:
        st.error("⚠️ Please enter a TikTok username")
    else:
        with st.spinner(f"🔍 Analyzing {video_limit} videos from @{username}... This may take a few minutes."):
            try:
                # Show progress
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                status_text.text("📥 Fetching videos...")
                progress_bar.progress(10)
                
                # Run analysis
                persona = analyze_channel(username, limit=video_limit)
                
                progress_bar.progress(100)
                status_text.text("✅ Analysis complete!")
                
                # Success message
                st.success(f"✅ Successfully analyzed @{username}!")
                
                # Display results
                st.markdown("---")
                st.subheader("🎭 Generated Persona")
                
                # Display persona in expandable sections
                with st.expander("📝 Role & Goal", expanded=True):
                    st.markdown(f"**Role:** {persona.get('role', 'N/A')}")
                    st.markdown(f"**Goal:** {persona.get('goal', 'N/A')}")
                
                with st.expander("📖 Backstory", expanded=True):
                    st.markdown(persona.get('backstory', 'N/A'))
                
                with st.expander("🎨 Style Guide", expanded=True):
                    style = persona.get('style_guide', {})
                    
                    st.markdown(f"**Tone:** {style.get('tone', 'N/A')}")
                    
                    if 'vocabulary' in style:
                        st.markdown("**Common Vocabulary:**")
                        vocab = style['vocabulary']
                        if isinstance(vocab, list):
                            st.markdown(", ".join([f"`{word}`" for word in vocab[:10]]))
                        else:
                            st.markdown(str(vocab))
                    
                    if 'pacing' in style:
                        st.markdown(f"**Pacing:** {style['pacing']}")
                    
                    if 'structure' in style:
                        st.markdown(f"**Structure:** {style['structure']}")
                
                # Raw JSON download
                st.markdown("---")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.download_button(
                        label="📥 Download Persona JSON",
                        data=json.dumps(persona, indent=2),
                        file_name=f"{username}.json",
                        mime="application/json"
                    )
                
                with col2:
                    persona_path = Path(f"personas/{username}.json")
                    if persona_path.exists():
                        st.success(f"💾 Saved to: `personas/{username}.json`")
                
                # Full JSON view
                with st.expander("🔍 View Full JSON"):
                    st.json(persona)
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)

# Existing Personas Section
st.markdown("---")
st.header("📚 Existing Personas")

personas_dir = Path("personas")

if personas_dir.exists():
    persona_files = list(personas_dir.glob("*.json"))
    
    if persona_files:
        st.info(f"Found **{len(persona_files)}** saved personas")
        
        for persona_file in sorted(persona_files):
            with st.expander(f"👤 {persona_file.stem}"):
                col1, col2 = st.columns([5, 1])
                
                with col1:
                    try:
                        with open(persona_file, 'r') as f:
                            p = json.load(f)
                            st.json(p)
                    except Exception as e:
                        st.error(f"Failed to load {persona_file.name}: {e}")
                
                with col2:
                    from utils.file_io import delete_persona
                    if st.button("🗑️ Delete", key=f"del_{persona_file.stem}"):
                        if delete_persona(persona_file.stem):
                            st.success("Deleted!")
                            st.rerun()
                        else:
                            st.error("Failed to delete")
    else:
        st.info("No personas yet. Analyze a channel above to create one!")
else:
    st.info("No personas directory found")


