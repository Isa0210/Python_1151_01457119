import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

# 城市名稱 -> (緯度, 經度)
CITIES = {
    "基隆": (25.1276, 121.7392),
    "台北": (25.0330, 121.5654),
    "台中": (24.1477, 120.6736),
    "高雄": (22.6273, 120.3014),
}


def get_weather(name, lat, lon):
    """向 Open-Meteo 查詢單一城市的即時天氣，成功回傳 dict，失敗回傳 None。"""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,wind_speed_10m",
        "timezone": "Asia/Taipei",
    }
    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()  # HTTP 狀態碼非 2xx 時拋出例外
        data = response.json()

        current = data["current"]
        units = data["current_units"]
        return {
            "name": name,
            "temp": current["temperature_2m"],
            "wind": current["wind_speed_10m"],
            "temp_unit": units["temperature_2m"],
            "wind_unit": units["wind_speed_10m"],
            "time": current["time"],
        }
    except requests.exceptions.Timeout:
        print(f"[錯誤] {name}：請求逾時（超過 10 秒）")
    except requests.exceptions.RequestException as e:
        print(f"[錯誤] {name}：網路或 HTTP 錯誤 -> {e}")
    except (KeyError, ValueError) as e:
        print(f"[錯誤] {name}：資料格式異常 -> {e}")
    return None


def main():
    results = []
    for name, (lat, lon) in CITIES.items():
        weather = get_weather(name, lat, lon)
        if weather is not None:
            results.append(weather)

    if not results:
        print("沒有取得任何城市的天氣資料。")
        return

    print("=" * 40)
    print("台灣各縣市即時天氣")
    print("=" * 40)
    for w in results:
        print(f"{w['name']}：氣溫 {w['temp']}{w['temp_unit']}，"
              f"風速 {w['wind']} {w['wind_unit']}（觀測時間 {w['time']}）")

    hottest = max(results, key=lambda w: w["temp"])
    coldest = min(results, key=lambda w: w["temp"])

    print("-" * 40)
    print(f"氣溫最高：{hottest['name']}（{hottest['temp']}{hottest['temp_unit']}）")
    print(f"氣溫最低：{coldest['name']}（{coldest['temp']}{coldest['temp_unit']}）")


if __name__ == "__main__":
    main()