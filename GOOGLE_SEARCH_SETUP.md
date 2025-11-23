# 🔧 Setup Instructions for Google Custom Search

To use Google Search with the agent, you need two things: an **API Key** and a **Search Engine ID**.

## 1. Get Google API Key 🔑

1. Go to the **[Google Cloud Console](https://console.cloud.google.com/)**.
2. Create a new project (e.g., "AI-Agent-Search") or select an existing one.
3. Search for **"Custom Search API"** in the search bar at the top and click **Enable**.
4. Go to **Credentials** (in the left sidebar).
5. Click **+ CREATE CREDENTIALS** and select **API Key**.
6. Copy the generated key (starts with `AIza...`).

## 2. Get Search Engine ID (CX) 🔍

1. Go to **[Programmable Search Engine](https://programmablesearchengine.google.com/controlpanel/all)**.
2. Click **Add**.
3. **Name**: Anything (e.g., "Agent Search").
4. **What to search**: Select **"Search the entire web"**.
5. Click **Create**.
6. On the overview page, look for **"Search Engine ID"** (it looks like `abc12345...`).

## 3. Update .env File 📝

Add these two lines to your `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
GOOGLE_CSE_ID=your_search_engine_id_here
```

## 4. Verify

Once added, I will update the agent to use these keys!
