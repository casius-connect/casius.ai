# TikTok AI Agent Platform

A multi-agent AI platform for analyzing TikTok creators, researching topics, and generating persona-matched content scripts. Built with CrewAI and Google Gemini.

## 🎯 Overview

This platform provides three powerful AI agents:

1. **Channel Analyzer** - Analyzes TikTok channels to create detailed creator personas
2. **AI Researcher** - Researches topics using web search
3. **Script Writer** - Generates TikTok scripts that match creator personas

## ✨ Features

- **Video Analysis**: Downloads and transcribes TikTok videos using Gemini's multimodal capabilities
- **Persona Generation**: Creates structured JSON profiles capturing creator style, tone, vocabulary, and pacing
- **Research Integration**: Finds and validates information from multiple sources
- **Persona Matching**: Generates scripts that authentically match a creator's unique voice
- **Modular Architecture**: Clean separation of agents, utilities, and prompts
- **CLI & Library**: Use as command-line tool or import into Streamlit apps

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/casius-connect/casius.ai.git
cd casius.ai
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 5. Run the CLI

```bash
# Analyze a TikTok channel
python run.py analyze fireship_dev --limit 10

# Research a topic
python run.py research "RAG in AI"

# Write a script
python run.py script "RAG in AI" --persona fireship_dev
```

## 📖 CLI Reference

### Analyze Command

Analyzes a TikTok channel and generates a creator persona.

```bash
python run.py analyze <username> [--limit N]
```

**Arguments:**
- `username` - TikTok username (without @)

**Options:**
- `--limit N` - Number of videos to analyze (default: 10)

**Example:**
```bash
# Analyze 10 videos from fireship_dev
python run.py analyze fireship_dev --limit 10

# Quick analysis with 3 videos
python run.py analyze hollymarstonn --limit 3
```

**Output:**
- Persona JSON saved to `personas/<username>.json`
- Downloads videos to `temp_videos/`

---

### Research Command

Researches a topic using web search.

```bash
python run.py research "<topic>" [--max-articles N]
```

**Arguments:**
- `topic` - Topic to research

**Options:**
- `--max-articles N` - Maximum articles to find (default: 5)

**Example:**
```bash
python run.py research "RAG in AI" --max-articles 5
python run.py research "Gemini 2.0 features"
```

**Output:**
- Prints research summary to console

---

### Script Command

Writes a TikTok script for a topic.

```bash
python run.py script "<topic>" [--persona NAME] [--research]
```

**Arguments:**
- `topic` - Script topic

**Options:**
- `--persona NAME` - Match the style of this persona (use filename from `personas/` without .json)
- `--research` - Research the topic before writing the script

**Examples:**
```bash
# Write a script matching fireship_dev's style
python run.py script "RAG in AI" --persona fireship_dev

# Research and write a script
python run.py script "New AI models 2024" --research

# Combine both
python run.py script "Gemini 2.0" --persona fireship_dev --research
```

**Output:**
- Prints script to console

## 🧩 Project Structure

```
casius.ai/
├── agents/                  # Agent modules (importable)
│   ├── channel_analyzer.py # Analyzes TikTok channels
│   ├── researcher.py        # Researches topics
│   └── script_writer.py     # Writes scripts
├── utils/                   # Shared utilities
│   ├── llm.py              # LLM configuration
│   ├── video.py            # Video download/processing
│   └── file_io.py          # File I/O operations
├── prompts/                 # Agent configurations (JSON)
│   ├── channel_analyzer.json
│   ├── researcher.json
│   └── script_writer.json
├── personas/                # Generated personas
├── temp_videos/            # Downloaded videos
├── tools/                  # Custom tools
├── run.py                  # CLI entry point
├── requirements.txt
└── .env
```

## 🔌 Streamlit Integration

Import agents as library modules:

```python
from agents import analyze_channel, research_topic, write_script

# Analyze a channel
persona = analyze_channel("fireship_dev", limit=10)

# Research a topic
summary = research_topic("RAG in AI", max_articles=5)

# Write a script
script = write_script(
    topic="RAG in AI",
    research_summary=summary,
    persona="fireship_dev"
)
```

### Example Streamlit Page

```python
import streamlit as st
from agents import analyze_channel

st.title("📊 Channel Analyzer")

username = st.text_input("TikTok Username")
limit = st.slider("Videos to Analyze", 3, 20, 10)

if st.button("Analyze"):
    with st.spinner("Analyzing channel..."):
        persona = analyze_channel(username, limit=limit)
        st.json(persona)
```

## 🛠️ Technologies

- **[CrewAI](https://www.crewai.com/)** - Multi-agent orchestration
- **[Google Gemini](https://ai.google.dev/)** - LLM and multimodal video processing
- **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** - TikTok video downloading
- **[DuckDuckGo Search](https://pypi.org/project/duckduckgo-search/)** - Web research
- **[LiteLLM](https://docs.litellm.ai/)** - LLM provider abstraction

## 📊 Example Persona Output

```json
{
  "role": "Rapid-Fire Tech Analyst & Developer Educator",
  "goal": "To condense complex technology topics into highly engaging, short-form videos",
  "backstory": "An experienced software developer with a cynical yet humorous stance",
  "style_guide": {
    "tone": "Highly informative, Sarcastic, Cynical, Authoritative",
    "vocabulary": ["segfault", "PR got rejected", "based", "touch grass"],
    "pacing": "Extremely fast delivery with rapid cuts and dynamic graphics",
    "structure": "Dramatic Hook → Technical Breakdown → Sarcastic Commentary → Cynical Takeaway"
  }
}
```

## ⚠️ Limitations & Future Improvements

### Current Limitations
- **yt-dlp Warnings**: May show browser impersonation warnings (safe to ignore if videos download)
- **Rate Limits**: Gemini API has rate limits for video processing
- **Video Download**: Requires stable internet connection

### Future Enhancements
- [ ] Add video editing/thumbnail generation agents
- [ ] TikTok Analytics API integration
- [ ] Batch persona generation
- [ ] Script performance tracking
- [ ] Multi-platform support (YouTube Shorts, Instagram Reels)

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

Built with [CrewAI](https://www.crewai.com/) and [Google Gemini](https://ai.google.dev/).
