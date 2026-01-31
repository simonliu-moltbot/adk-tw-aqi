import os
import requests
import logging
from typing import List, Dict, Any, Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MOENV_API_KEY = os.getenv("MOENV_API_KEY")
API_URL = "https://data.moenv.gov.tw/api/v2/aqx_p_432"

def _fetch_aqi_data() -> List[Dict[str, Any]]:
    """Helper to fetch raw data from MOENV."""
    if not MOENV_API_KEY:
        # Fallback for demo/testing if no key provided? 
        # Ideally we should raise an error, but let's try to be helpful.
        # User needs to apply at data.moenv.gov.tw
        logger.error("MOENV_API_KEY not set.")
        return []

    try:
        params = {
            "api_key": MOENV_API_KEY,
            "limit": 1000,
            "sort": "ImportDate desc",
            "format": "JSON"
        }
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # The structure is usually {'records': [...] }
        return data.get("records", [])
    except Exception as e:
        logger.error(f"Failed to fetch AQI data: {e}")
        return []

def get_current_aqi_by_county(county: str) -> str:
    """
    Get current AQI status for all stations in a specific county.
    
    Args:
        county: Name of the county (e.g., "臺北市", "台中市", "Kaohsiung").
                Supports partial matching (e.g. "台北" matches "臺北市").
    
    Returns:
        String summary of AQI in that county.
    """
    records = _fetch_aqi_data()
    if not records:
        return "無法取得資料 (Unable to fetch data). 請確認 MOENV_API_KEY 已設定。"

    # Normalize input
    target = county.replace("台", "臺").strip()
    
    found_stations = []
    for r in records:
        c_name = r.get("county", "")
        if target in c_name:
            found_stations.append(r)
    
    if not found_stations:
        return f"找不到 '{county}' 的監測站資料。"

    # Format output
    result = [f"📊 **{county} 空氣品質報告** (Data Source: MOENV):"]
    for s in found_stations:
        site = s.get("sitename", "Unknown")
        aqi = s.get("aqi", "N/A")
        status = s.get("status", "Unknown")
        pollutant = s.get("pollutant", "")
        
        line = f"- {site}: AQI **{aqi}** ({status})"
        if pollutant:
            line += f" | 主要汙染物: {pollutant}"
        result.append(line)
        
    return "\n".join(result)

def get_aqi_by_site(site_name: str) -> str:
    """
    Get AQI for a specific monitoring station (e.g., "士林", "楠梓").
    """
    records = _fetch_aqi_data()
    if not records:
        return "無法取得資料。"

    target = site_name.strip()
    for r in records:
        if r.get("sitename") == target:
            aqi = r.get("aqi", "N/A")
            status = r.get("status", "Unknown")
            pm25 = r.get("pm2.5", "N/A")
            pm10 = r.get("pm10", "N/A")
            pub_time = r.get("publishtime", "Unknown")
            
            return (
                f"📍 **{target} 測站即時資訊**\n"
                f"🕒 更新時間: {pub_time}\n"
                f"-----------------------\n"
                f"🏭 AQI 指數: {aqi} ({status})\n"
                f"🌫️ PM2.5: {pm25} μg/m3\n"
                f"🌪️ PM10: {pm10} μg/m3"
            )
            
    return f"找不到測站 '{site_name}'。"

def list_all_counties() -> str:
    """List all available counties with monitoring stations."""
    records = _fetch_aqi_data()
    if not records:
        return "無法取得資料。"
        
    counties = sorted(list(set(r.get("county") for r in records if r.get("county"))))
    return "可用縣市列表: " + ", ".join(counties)
