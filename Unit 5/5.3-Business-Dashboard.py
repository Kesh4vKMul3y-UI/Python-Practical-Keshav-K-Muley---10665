# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 5  (Data Manipulation & Visualization)
#  Question    : 5.3  Executive Business Analytics Dashboard
# ==============================================================

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# ---------------- 1. 12-month dataset (values in Rs. thousand) ----------------
M = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

d = pd.DataFrame({
    "Month": M,
    "Revenue": [420, 455, 510, 480, 530, 590, 615, 600, 640, 710, 780, 860],
    "Expenses": [350, 370, 395, 400, 415, 440, 455, 450, 470, 505, 540, 585],
    "Ad Spend": [30, 34, 40, 36, 42, 50, 52, 49, 55, 63, 72, 80],
})
d["Profit"] = d["Revenue"] - d["Expenses"]

c = pd.Series({"Electronics": 2380, "Clothing": 1640, "Home & Kitchen": 1210,
               "Books": 690, "Sports": 770})          # category totals

r = np.random.default_rng(10665)
o = r.gamma(shape=2.2, scale=900, size=600)          # 600 order values in Rs.

print("=" * 55)
print("MONTHLY DATA (Rs. thousand)")
print("=" * 55)
print(d.to_string(index=False))
print()
print("Category totals (Rs. thousand):")
print(c.to_string())

k = FuncFormatter(lambda v, p: f"Rs.{v:,.0f}k")
plt.style.use("ggplot")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# ---------------- (1) line plot: revenue vs expenses ----------------
a = axes[0, 0]
a.plot(d["Month"], d["Revenue"], marker="o", linewidth=2.2, color="#1f77b4", label="Revenue")
a.plot(d["Month"], d["Expenses"], marker="s", linewidth=2.2, color="#d62728",
       linestyle="--", label="Expenses")
a.set_title("Monthly Revenue vs Expenses", fontweight="bold")
a.set_xlabel("Month")
a.set_ylabel("Amount")
a.yaxis.set_major_formatter(k)
a.legend(loc="upper left")

# ---------------- (2) scatter plot: ad spend vs profit ----------------
a = axes[0, 1]
a.scatter(d["Ad Spend"], d["Profit"], s=120, color="#2ca02c", edgecolor="black",
          alpha=0.85, label="Months")
a.set_title("Advertising Spend vs Profit", fontweight="bold")
a.set_xlabel("Ad spend")
a.set_ylabel("Profit")
a.xaxis.set_major_formatter(k)
a.yaxis.set_major_formatter(k)
a.legend(loc="upper left")

# ---------------- (3) bar chart: category-wise sales ----------------
a = axes[1, 0]
c = c.sort_values(ascending=False)
b = a.bar(c.index, c.values, color=["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"],
          edgecolor="black", label="Yearly sales")
a.bar_label(b, labels=[f"{v:,}k" for v in c.values], padding=3, fontsize=9)
a.set_title("Category-wise Sales", fontweight="bold")
a.set_xlabel("Product category")
a.set_ylabel("Sales")
a.yaxis.set_major_formatter(k)
a.set_ylim(0, c.max() * 1.15)
a.tick_params(axis="x", rotation=15)
a.legend()

# ---------------- (4) histogram: order value distribution ----------------
a = axes[1, 1]
a.hist(o, bins=30, color="#8172B3", edgecolor="white", alpha=0.9, label="Orders")
a.set_title("Order Value Distribution", fontweight="bold")
a.set_xlabel("Order value")
a.set_ylabel("Number of orders")
a.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"Rs.{v:,.0f}"))
a.legend()

fig.suptitle("Executive Business Analytics Dashboard - FY 2025-26", fontsize=18, fontweight="bold")
fig.tight_layout()
fig.savefig("Dashboard.png", dpi=200)
plt.close(fig)

print()
print("Saved Dashboard.png")
