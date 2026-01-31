# Taiwan AQI Agent (台灣空氣品質小幫手) 🇹🇼

Use Google ADK to build an AI agent that checks real-time air quality in Taiwan.
使用 Google ADK 建構的 AI 代理，可查詢台灣即時空氣品質資訊。

## Features / 功能
- 🌍 **Check by County**: "Taipei air quality" (查詢縣市空品)
- 📍 **Check by Station**: "Nanzi AQI" (查詢特定測站)
- ⚠️ **Health Advice**: Provides warnings for high AQI. (提供健康建議)

## Setup / 設定
1. **Get API Key**:
   - You need a Google Cloud API Key for Gemini.
   - You need a **MOENV API Key** from [Taiwan Ministry of Environment Open Data](https://data.moenv.gov.tw/).
   - Note: If you don't have a MOENV key, you can try registering for a free one.

2. **Environment Variables**:
   Create a `.env` file:
   ```bash
   GOOGLE_API_KEY=your_gemini_key
   MOENV_API_KEY=your_moenv_key
   ```

## Usage / 使用方法

### Option 1: Docker (Recommended)
```bash
make build
make run
# Open http://localhost:8000
```

### Option 2: Local Dev
```bash
pip install -r requirements.txt
make dev
# Open http://localhost:8000
```

### Option 3: CLI
```bash
python -m tw_aqi.main
```

## Data Source / 資料來源
- [Ministry of Environment Open Data Platform](https://data.moenv.gov.tw/) (環境部環境資料開放平臺)
