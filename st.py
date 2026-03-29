import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# --- 1. 設定：祝日リスト ---
japanese_holidays = [
    "2024-04-29", "2024-05-03", "2024-05-04", "2024-05-05", "2024-05-06",
    "2024-07-15", "2024-08-11", "2024-08-12", "2024-09-16", "2024-09-22",
    "2024-09-23", "2024-10-14", "2024-11-03", "2024-11-04", "2024-11-23",
    "2025-01-01", "2025-01-13", "2025-02-11", "2025-02-23", "2025-02-24",
    "2025-03-20"
]

# --- 2. 氏名生成用の素材 ---
surnames = ["佐藤", "鈴木", "高橋", "田中", "伊藤", "渡辺", "山本", "中村", "小林", "加藤", "吉田", "山田", "佐々木", "山口", "松本", "井上", "木村", "林", "斎藤", "清水", "山崎", "阿部", "森", "池田", "橋本", "石川", "山下", "小川", "岡田", "長谷川"]
names_boy = ["大翔", "悠真", "陽翔", "湊", "蓮", "蒼", "樹", "朝陽", "颯太", "結翔", "真尋", "陽太", "琉生", "晴真", "大和", "悠人", "健太", "一輝", "海斗", "翔", "翼", "拓海", "亮太", "大介", "駿", "輝", "和也", "達也", "誠", "智也"]
names_girl = ["陽葵", "凛", "結菜", "芽依", "結愛", "莉子", "咲良", "紬", "葵", "依夜", "美月", "彩葉", "心春", "愛莉", "杏", "結衣", "花音", "詩織", "栞", "美羽", "萌", "七海", "遥", "菜々子", "舞", "くるみ", "優奈", "明日香", "琴音", "真央"]

# --- 3. 登校日の判定 ---
start_date, end_date = datetime(2024, 4, 1), datetime(2025, 3, 31)
school_days = []
vacations = [(datetime(2024, 4, 1), datetime(2024, 4, 7)), (datetime(2024, 7, 22), datetime(2024, 8, 31)), (datetime(2024, 12, 23), datetime(2025, 1, 3)), (datetime(2025, 3, 24), datetime(2025, 3, 31))]

current = start_date
while current <= end_date:
    d_str = current.strftime('%Y-%m-%d')
    if current.weekday() < 5 and d_str not in japanese_holidays and not any(s <= current <= e for s, e in vacations):
        school_days.append(d_str)
    current += timedelta(days=1)

# --- 4. 児童名簿の作成（児童ID付与） ---
students = []
student_id_counter = 1001  # 1001番からスタート
for g in range(1, 7):
    for c in range(1, 4):
        for n in range(1, 43):
            gender = '女' if n % 2 != 0 else '男'
            name = np.random.choice(surnames) + " " + (np.random.choice(names_girl) if gender == '女' else np.random.choice(names_boy))
            
            students.append({
                '児童ID': str(student_id_counter),
                '学年': g, 
                'クラス': c, 
                '番号': n, 
                '氏名': name, 
                '性別': gender, 
                '不登校': (n == 1)
            })
            student_id_counter += 1

# --- 5. 出欠データの生成 ---
all_rows = []
for d in school_days:
    month = int(d.split('-')[1])
    for s in students:
        p = np.random.rand()
        if s['不登校']:
            status = '事故欠' if p < 0.85 else '出席'
        else:
            if p < 0.965: status = '出席'
            elif p < 0.980: status = '病欠'
            elif p < 0.988: status = '遅刻'
            elif p < 0.993: status = '早退'
            elif p < 0.997: status = '出席停止'
            else: status = np.random.choice(['忌引き', '出席扱い', '遅刻早退', '事故欠'])
            
            # 6年生の受験期補正
            if s['学年'] == 6 and month in [1, 2] and status == '出席' and np.random.rand() < 0.04:
                status = '事故欠'
        
        # 児童IDを含む列順で格納
        all_rows.append([d, s['児童ID'], s['学年'], s['クラス'], s['番号'], s['氏名'], s['性別'], status])

# --- 6. CSV保存 ---
columns = ['日付', '児童ID', '学年', 'クラス', '出席番号', '氏名', '性別', '出欠種別']
df = pd.DataFrame(all_rows, columns=columns)
df.to_csv('elementary_attendance_v3.csv', index=False, encoding='utf_8_sig')
print("児童ID付きCSVの生成が完了しました！")