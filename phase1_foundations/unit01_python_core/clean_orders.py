"""
第一阶段 · 单元 1 练习：读取 orders.csv -> 去重 -> 输出汇总文件

怎么运行这个文件？在终端执行：
    python3 phase1_foundations/unit01_python_core/clean_orders.py
"""

import csv
from pathlib import Path

# orders.csv 和当前脚本在同一个文件夹下
DATA_FILE = Path(__file__).parent / "orders.csv"
SUMMARY_FILE = Path(__file__).parent / "summary.txt"


# 第 1 步：读取 orders.csv，打印总行数和前 3 行
# 提示：
#with open(DATA_FILE, mode="r", encoding="utf-8") as f:
#    reader = csv.DictReader(f)
#    rows = list(reader)
#for i, row in enumerate(rows[:3]):
#    if i < 3:
#        print(row)
#print(f"总行数: {len(rows)}")
def load_orders(file_path: Path) -> list[dict]:
    with open(file_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

# 第 2 步：根据 order_id 去重
# 提示：新建一个 seen_ids = set() 和 clean_rows = []
def deduplicate_orders(rows: list[dict]) -> list[dict]:
    seen_ids = set()
    clean_rows = []
    for row in rows:
        order_id = row["order_id"]
        if order_id not in seen_ids:
            seen_ids.add(order_id)
            clean_rows.append(row)
    return clean_rows

rows = load_orders(DATA_FILE)
print(f"总行数: {len(rows)}")
clean_rows = deduplicate_orders(rows)
print(f"去重后总行数: {len(clean_rows)}")

# ==========================================
# 第 3 步：统计总订单数、“已完成”订单总金额、各城市订单数
# ==========================================
def summarize_orders(clean_rows: list[dict]) -> dict:
    complete_amount = 0.0
    city_counts = {}
    for row in clean_rows:
        if row["status"] == "已完成":
            complete_amount += float(row["amount"])
        city = row["city"]
        city_counts[city] = city_counts.get(city, 0) + 1
    return {
        "total_orders": len(clean_rows),
        "complete_amount": complete_amount,
        "city_counts": city_counts
    }

# ==========================================
# 第 4 步：把汇总结果写入 SUMMARY_FILE (summary.txt)
# ==========================================
def write_summary(summary: dict, file_path: Path):
    with open(file_path, mode="w", encoding="utf-8") as f:
        f.write(f"总订单数: {summary['total_orders']}\n")
        f.write(f"已完成订单总金额: {summary['complete_amount']:.2f}\n")
        f.write("各城市订单数:\n")
        for city, count in summary["city_counts"].items():
            f.write(f"{city}: {count}\n")
    print(f"汇总结果已写入 {file_path}")

def main():
    rows = load_orders(DATA_FILE)
    print(f"总行数: {len(rows)}")
    clean_rows = deduplicate_orders(rows)
    print(f"去重后总行数: {len(clean_rows)}")
    summary = summarize_orders(clean_rows)
    write_summary(summary, SUMMARY_FILE)
if __name__ == "__main__":
    main()

# complete_amount = 0.0
# city_counts = {}

# for row in clean_rows:
# #判断完成状态
#     if row["status"] == "已完成":
#         complete_amount += float(row["amount"])
    
#     city = row["city"]
#     city_counts[city] = city_counts.get(city,0)+1
# print(f"已完成订单总金额: {complete_amount:.2f}")
# print(f"各城市订单数: {city_counts}")

# ==========================================
# 第 4 步：把汇总结果写入 SUMMARY_FILE (summary.txt)
# ==========================================
# with open(SUMMARY_FILE, mode="w", encoding="utf-8") as f:
#     f.write(f"总订单数: {len(clean_rows)}\n")
#     f.write(f"已完成订单总金额: {complete_amount:.2f}\n")
#     f.write("各城市订单数:\n")
#     for city, count in city_counts.items():
#         f.write(f"{city}: {count}\n")
# print(f"汇总结果已写入 {SUMMARY_FILE}")
