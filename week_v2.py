import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# 中文字型
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False

# =========================
# 使用者輸入生日
# =========================
birthday_str = input("請輸入生日 (YYYY-MM-DD): ")

# 轉換日期
birthday = datetime.strptime(birthday_str, "%Y-%m-%d")

# 取得今天日期
today = datetime.now()

# =========================
# 計算年齡與週數
# =========================

# 活了幾天
days_lived = (today - birthday).days

# 活了幾週
weeks_lived = days_lived // 7

# 年齡（歲）
current_age = days_lived // 365

# =========================
# 人生總週數設定
# =========================
total_years = 90
weeks_per_year = 52
total_weeks = total_years * weeks_per_year

# 防止超過90歲
weeks_lived = min(weeks_lived, total_weeks)

# =========================
# 建立資料
# =========================
life_weeks = np.zeros(total_weeks, dtype=bool)

# 未來週數設為 True
life_weeks[weeks_lived:] = True

# =========================
# 繪圖
# =========================
fig, ax = plt.subplots(figsize=(20, 8))

ax.imshow(
    life_weeks.reshape((total_years, weeks_per_year)),
    cmap='Greys',
    aspect='auto'
)

# 每10年畫線
for y in range(0, total_years, 10):
    ax.axhline(y - 0.5, color='red', linewidth=1)

# 目前位置
row = weeks_lived // weeks_per_year
col = weeks_lived % weeks_per_year

ax.scatter(col, row, color='blue', s=40)

# 座標軸
ax.set_xticks(np.arange(0, weeks_per_year, 4))
ax.set_yticks(np.arange(0, total_years, 5))

ax.set_xlabel('一年中的週數')
ax.set_ylabel('年齡')

# 標題
ax.set_title(
    f'人生週曆（假設活到 {total_years} 歲）\n'
    f'目前年齡：約 {current_age} 歲 | '
    f'已經過 {weeks_lived:,} 週'
)

plt.tight_layout()
plt.show()