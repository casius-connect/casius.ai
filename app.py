import streamlit as st

# Page configuration
st.set_page_config(
    page_title="TikTok AI Agent Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 1rem;
        color: white;
        margin-bottom: 1rem;
    }
    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .feature-desc {
        font-size: 1rem;
        opacity: 0.9;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🤖 TikTok AI Agent Platform</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Analyze creators, research topics, and generate persona-matched scripts with AI</p>', unsafe_allow_html=True)

# Introduction
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">📊 Channel Analyzer</div>
        <div class="feature-desc">Analyze TikTok channels and generate detailed creator personas using AI video analysis</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">🔍 AI Researcher</div>
        <div class="feature-desc">Research any topic using advanced web search and get comprehensive summaries</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-title">✍️ Script Writer</div>
        <div class="feature-desc">Generate TikTok scripts that match any creator's unique voice and style</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# How it works
st.header("🚀 How It Works")

tab1, tab2, tab3 = st.tabs(["📊 Analyze", "🔍 Research", "✍️ Write"])

with tab1:
    st.markdown("""
    ### Channel Analyzer Workflow
    
    1. **Enter a TikTok username** (e.g., `fireship_dev`)
    2. **Select number of videos** to analyze (3-20 videos)
    3. **AI processes videos** using Gemini's multimodal capabilities:
       - Downloads videos using `yt-dlp`
       - Transcribes audio
       - Analyzes visual style, tone, and delivery
    4. **Generates a JSON persona** with:
       - Role and goal
       - Backstory
       - Style guide (tone, vocabulary, pacing, structure)
    
    **Output**: Detailed creator persona saved to `personas/` folder
    """)

with tab2:
    st.markdown("""
    ### AI Researcher Workflow
    
    1. **Enter a topic** (e.g., "RAG in AI", "Latest AI news")
    2. **AI searches the web** using Tavily's advanced search
    3. **Aggregates information** from multiple reliable sources
    4. **Generates comprehensive summary** with:
       - Key findings
       - Source citations
       - Relevant URLs
    
    **Output**: Research summary with verifiable sources
    """)

with tab3:
    st.markdown("""
    ### Script Writer Workflow
    
    1. **Enter a topic** for your script
    2. **Optional**: Select a persona to match style
    3. **Optional**: Research topic first for accurate content
    4. **AI generates a TikTok script** with:
       - Attention-grabbing hook
       - Clear main content
       - Strong call to action
       - Persona-matched tone and vocabulary
    
    **Output**: Ready-to-record TikTok script (45-60 seconds)
    """)

st.markdown("---")

# Quick Start
st.header("⚡ Quick Start")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🎯 Popular Use Cases")
    st.markdown("""
    - **Content Creators**: Analyze your own channel or competitors
    - **Marketers**: Research trending topics and generate on-brand content
    - **AI Enthusiasts**: Understand how AI agents work together
    - **Educators**: Create educational content with proper research
    """)

with col2:
    st.subheader("🛠️ Tech Stack")
    st.markdown("""
    - **CrewAI**: Multi-agent orchestration
    - **Google Gemini**: LLM and video processing
    - **Tavily**: AI-optimized web search
    - **yt-dlp**: TikTok video downloading
    - **Streamlit**: Beautiful web interface
    """)

st.markdown("---")

# Navigation
st.header("🧭 Navigation")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("👈 Use the **sidebar** to navigate between agents")

with col2:
    st.success("💡 Start with **Channel Analyzer** to create a persona")

with col3:
    st.warning("📝 Use **Script Writer** with a persona for best results")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    Built with ❤️ using CrewAI and Google Gemini | 
    <a href="https://github.com/casius-connect/casius.ai" target="_blank">GitHub</a>
</div>
""", unsafe_allow_html=True)
