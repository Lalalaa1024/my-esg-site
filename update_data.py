import yfinance as yf
import json
import re

# 定義追蹤名單
stocks = {
    "2330.TW": "台積電",
    "2886.TW": "兆豐金",
    "2412.TW": "中華電",
    "2884.TW": "玉山金"
}

def fetch_data():
    results = []
    for symbol, name in stocks.items():
        ticker = yf.Ticker(symbol)
        # 抓取最新股價
        hist = ticker.history(period="1d")
        price = round(hist['Close'].iloc[-1], 1)
        # 這裡我們手動維護 ESG 分數（因為 yfinance 的台股 ESG 覆蓋率較不穩）
        esg_scores = {
            "2330.TW": 85, "2886.TW": 95, "2412.TW": 92, "2884.TW": 91
        }
        results.append({
            "name": name,
            "symbol": symbol.split('.')[0],
            "price": price,
            "esg": esg_scores.get(symbol, 80)
        })
    return results

def update_html(data):
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 將抓取到的數據轉化為 JavaScript 變數
    json_data = json.dumps(data, ensure_ascii=False)
    # 使用正規表達式替換掉 index.html 裡的舊數據
    new_content = re.sub(r'const stockData = \[.*?\];', f'const stockData = {json_data};', content, flags=re.DOTALL)
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_content)

if __name__ == "__main__":
    data = fetch_data()
    update_html(data)
    print("數據已成功注入 index.html")
