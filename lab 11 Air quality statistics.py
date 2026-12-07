import sys
import numpy as np
import pandas as pd

CSV_PATH = "aqx_p_488.csv"  # 依實際檔名修改

df = pd.read_csv(CSV_PATH)

# 數值欄位轉成數字,無法轉換者變 NaN
for col in ["aqi", "pm2.5"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")


def stats(series):
    arr = series.dropna().to_numpy(dtype=float)
    print(f"平均: {np.mean(arr):.1f}")
    print(f"最高: {np.max(arr):.1f}")
    print(f"最低: {np.min(arr):.1f}")
    print(f"標準差: {np.std(arr):.1f}")  # 母體標準差(ddof=0)


def func1():
    print("全資料 AQI 統計:")
    stats(df["aqi"])


def func2():
    print("全資料 PM2.5 統計:")
    stats(df["pm2.5"])


def func3():
    print("縣市平均AQI排名:")
    avg = df.dropna(subset=["aqi"]).groupby("county")["aqi"].mean()
    avg = avg.sort_values(ascending=False)
    for county, v in avg.items():
        print(f"{county}:{v:.1f}")


def func4():
    print("每個縣市AQI最高的一筆資料:")
    valid = df.dropna(subset=["aqi"])
    idx = valid.groupby("county")["aqi"].idxmax()
    for i in idx:
        row = valid.loc[i]
        print(f"{row['county']} {row['sitename']} {row['aqi']:.1f} {row['datacreationdate']}")


funcs = {1: func1, 2: func2, 3: func3, 4: func4}
print("請輸入功能(1-4):")
for line in sys.stdin:          # 讀到 EOF 自動結束
    s = line.strip()
    if s == "":
        continue
    try:
        n = int(s)
        if n < 1 or n > 4:
            print("Error")
            continue
    except ValueError:
        print("Error")
        continue
    if n in funcs:
        funcs[n]()
    print("請輸入功能(1-4):")