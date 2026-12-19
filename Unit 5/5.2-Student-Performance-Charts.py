# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 5  (Data Manipulation & Visualization)
#  Question    : 5.2  Multi-Chart Student Performance Report
# ==============================================================

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")        # save charts to files without opening a window
import matplotlib.pyplot as plt

S = ["Maths", "Physics", "Chemistry", "English", "Computer"]
N = ["Aarav", "Diya", "Kabir", "Meera", "Rohan", "Sneha", "Arjun", "Isha",
     "Vivaan", "Ananya", "Kunal", "Pooja", "Rahul", "Tanvi", "Yash", "Neha",
     "Aditya", "Kavya", "Manav", "Riya", "Siddharth", "Nisha", "Om", "Priya"]

# ---------------- 1. build the DataFrame (24 students x 5 subjects) ----------------
r = np.random.default_rng(665)
d = pd.DataFrame({"Roll": range(101, 101 + len(N)), "Name": N})
b = r.normal(68, 12, len(N))                 # each student's general ability

for s in S:
    d[s] = np.clip(b + r.normal(0, 9, len(N)), 20, 100).round().astype(int)

# ---------------- 2. totals, percentage and grades ----------------
d["Total"] = d[S].sum(axis=1)
d["Percentage"] = (d["Total"] / (len(S) * 100) * 100).round(2)
d["Grade"] = pd.cut(d["Percentage"], bins=[0, 40, 50, 65, 80, 100.01],
                    labels=["F", "D", "C", "B", "A"], right=False)

a = d[S].mean().round(2)
g = d["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("=" * 85)
print("STUDENT MARKS")
print("=" * 85)
print(d.to_string(index=False))
print()
print("Subject averages:")
print(a.to_string())
print()
print("Grade counts:")
print(g.to_string())

plt.style.use("seaborn-v0_8-whitegrid")

# ---------------- 3a. bar chart: average marks per subject ----------------
f, x = plt.subplots(figsize=(9, 5.5))
c = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]
k = x.bar(a.index, a.values, color=c, edgecolor="black", label="Average marks")
x.bar_label(k, fmt="%.1f", padding=3, fontsize=10, fontweight="bold")
x.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
x.set_xlabel("Subject")
x.set_ylabel("Average marks (out of 100)")
x.set_ylim(0, 100)
x.grid(axis="y", linestyle=":", alpha=0.7)
x.legend(loc="upper right", frameon=True)
f.tight_layout()
f.savefig("Subject-Averages-Bar.png", dpi=300)
plt.close(f)

# ---------------- 3b. pie chart: grade distribution, top slice exploded ----------------
q = g[g > 0]
e = [0.12 if v == q.max() else 0 for v in q.values]    # explode the largest slice
k = {"A": "#2E8B57", "B": "#4C72B0", "C": "#F0A202", "D": "#E06C2B", "F": "#C0392B"}

f, x = plt.subplots(figsize=(7, 7))
p, t, z = x.pie(q.values, labels=[f"Grade {i}" for i in q.index], explode=e,
                autopct="%1.1f%%", startangle=90,
                colors=[k[i] for i in q.index],
                wedgeprops={"edgecolor": "white", "linewidth": 1.5})
for i in z:
    i.set_color("white")
    i.set_fontweight("bold")

x.set_title("Grade Distribution of Students", fontsize=14, fontweight="bold")
x.legend(p, [f"{i}: {v} student" + ("s" if v != 1 else "") for i, v in q.items()],
         title="Grades", loc="upper left", bbox_to_anchor=(0.9, 1))
x.axis("equal")
f.tight_layout()
f.savefig("Grade-Distribution-Pie.png", dpi=300, bbox_inches="tight")
plt.close(f)

# ---------------- 3c. histogram: overall percentages ----------------
f, x = plt.subplots(figsize=(9, 5.5))
x.hist(d["Percentage"], bins=range(30, 105, 5), color="#4C72B0", edgecolor="black",
       alpha=0.85, label="Number of students")
x.set_title("Distribution of Overall Percentage", fontsize=14, fontweight="bold")
x.set_xlabel("Percentage")
x.set_ylabel("Number of students")
x.grid(True, linestyle=":", alpha=0.7)
x.legend()
f.tight_layout()
f.savefig("Percentage-Histogram.png", dpi=300)
plt.close(f)

print()
print("Saved: Subject-Averages-Bar.png, Grade-Distribution-Pie.png, Percentage-Histogram.png")
