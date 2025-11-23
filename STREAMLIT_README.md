# 🚀 Running the Streamlit App

## Quick Start

Run the Streamlit app:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## App Structure

```
app.py                          # Home page
pages/
  ├── 1_📊_Channel_Analyzer.py  # Analyze TikTok channels
  ├── 2_🔍_AI_Researcher.py     # Research topics
  └── 3_✍️_Script_Writer.py     # Generate scripts
```

## Features

### 📊 Channel Analyzer
- Analyze 3-20 TikTok videos
- Generate detailed creator personas
- Download persona JSON
- View existing personas in sidebar

### 🔍 AI Researcher
- Research any topic using Tavily
- Get AI-generated summaries
- View source citations
- Save research for script writing
- Popular topics suggestions

### ✍️ Script Writer
- Generate TikTok scripts (45-60 sec)
- Match any persona's style
- Optionally research topic first
- Use recent research
- Download/copy scripts

## Tips

- **Start with Channel Analyzer** to create personas
- **Use AI Researcher** for accurate information
- **Combine both** in Script Writer for best results
- Navigate using the **sidebar**

## Keyboard Shortcuts

- `R` - Rerun the app
- `C` - Clear cache
- `Ctrl+C` in terminal - Stop the app

## Production Deployment

For production, consider:
- Streamlit Cloud (free tier available)
- Docker deployment
- Custom domain setup

See [Streamlit deployment docs](https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app) for more info.
