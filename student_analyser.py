import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

# ── Generate synthetic student dataset ──────────────────────────────────────
np.random.seed(42)
n = 200

names = [f"Student_{i:03d}" for i in range(1, n + 1)]
departments = np.random.choice(["CSE", "ECE", "ME", "Civil", "IT"], n)
genders = np.random.choice(["Male", "Female"], n)
attendance = np.random.randint(60, 100, n)

subjects = ["Maths", "Physics", "Chemistry", "English", "CS"]
marks = {sub: np.random.randint(35, 100, n) for sub in subjects}

df = pd.DataFrame({"Name": names, "Department": departments,
                   "Gender": genders, "Attendance (%)": attendance})
for sub, score in marks.items():
    df[sub] = score

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = (df["Total"] / (len(subjects) * 100)) * 100
df["Grade"] = pd.cut(df["Percentage"],
                     bins=[0, 40, 50, 60, 70, 80, 101],
                     labels=["F", "D", "C", "B", "A", "A+"])
df["Pass/Fail"] = df["Percentage"].apply(lambda x: "Pass" if x >= 40 else "Fail")

os.makedirs("output", exist_ok=True)
df.to_csv("output/student_results.csv", index=False)
print("✅ Dataset generated → output/student_results.csv")

# ── Analysis ─────────────────────────────────────────────────────────────────
print("\n📊 STUDENT RESULT ANALYSIS REPORT")
print("=" * 45)
print(f"Total Students   : {len(df)}")
print(f"Pass Rate        : {(df['Pass/Fail']=='Pass').mean()*100:.1f}%")
print(f"Average %        : {df['Percentage'].mean():.2f}%")
print(f"Highest %        : {df['Percentage'].max():.2f}%")
print(f"Lowest %         : {df['Percentage'].min():.2f}%")
print("\n📌 Grade Distribution:")
print(df["Grade"].value_counts().sort_index().to_string())
print("\n📌 Department-wise Average %:")
print(df.groupby("Department")["Percentage"].mean().round(2).to_string())
print("\n📌 Top 5 Students:")
print(df.nlargest(5, "Percentage")[["Name","Department","Percentage","Grade"]].to_string(index=False))

# ── Visualisations ────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("Student Result Analysis Dashboard", fontsize=18, fontweight="bold", y=1.01)

# 1. Grade Distribution Bar
grade_counts = df["Grade"].value_counts().sort_index()
colors = ["#e74c3c","#e67e22","#f1c40f","#2ecc71","#3498db","#9b59b6"]
axes[0,0].bar(grade_counts.index, grade_counts.values, color=colors[:len(grade_counts)])
axes[0,0].set_title("Grade Distribution", fontweight="bold")
axes[0,0].set_xlabel("Grade"); axes[0,0].set_ylabel("Number of Students")
for i, v in enumerate(grade_counts.values):
    axes[0,0].text(i, v + 0.5, str(v), ha="center", fontsize=9)

# 2. Department-wise Average
dept_avg = df.groupby("Department")["Percentage"].mean().sort_values(ascending=False)
bars = axes[0,1].barh(dept_avg.index, dept_avg.values, color="#3498db")
axes[0,1].set_title("Department-wise Average %", fontweight="bold")
axes[0,1].set_xlabel("Average Percentage")
for bar, val in zip(bars, dept_avg.values):
    axes[0,1].text(val + 0.3, bar.get_y() + bar.get_height()/2,
                   f"{val:.1f}%", va="center", fontsize=9)

# 3. Pass/Fail Pie
pf = df["Pass/Fail"].value_counts()
axes[0,2].pie(pf.values, labels=pf.index, autopct="%1.1f%%",
              colors=["#2ecc71","#e74c3c"], startangle=90,
              wedgeprops={"edgecolor":"white","linewidth":2})
axes[0,2].set_title("Pass / Fail Distribution", fontweight="bold")

# 4. Subject-wise Average
subj_avg = df[subjects].mean().sort_values(ascending=False)
axes[1,0].bar(subj_avg.index, subj_avg.values, color="#9b59b6")
axes[1,0].set_title("Subject-wise Average Marks", fontweight="bold")
axes[1,0].set_xlabel("Subject"); axes[1,0].set_ylabel("Average Marks")
axes[1,0].set_ylim(0, 100)
for i, v in enumerate(subj_avg.values):
    axes[1,0].text(i, v + 0.5, f"{v:.1f}", ha="center", fontsize=9)

# 5. Attendance vs Percentage Scatter
scatter = axes[1,1].scatter(df["Attendance (%)"], df["Percentage"],
                            c=df["Percentage"], cmap="RdYlGn", alpha=0.7, s=40)
axes[1,1].set_title("Attendance vs Performance", fontweight="bold")
axes[1,1].set_xlabel("Attendance (%)"); axes[1,1].set_ylabel("Percentage (%)")
plt.colorbar(scatter, ax=axes[1,1], label="Score %")

# 6. Gender-wise Performance Box
male = df[df["Gender"]=="Male"]["Percentage"]
female = df[df["Gender"]=="Female"]["Percentage"]
bp = axes[1,2].boxplot([male, female], labels=["Male","Female"],
                       patch_artist=True,
                       boxprops=dict(facecolor="#3498db", alpha=0.6),
                       medianprops=dict(color="red", linewidth=2))
bp["boxes"][1].set_facecolor("#e91e8c")
axes[1,2].set_title("Gender-wise Score Distribution", fontweight="bold")
axes[1,2].set_ylabel("Percentage (%)")

plt.tight_layout()
plt.savefig("output/dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("\n✅ Dashboard saved → output/dashboard.png")

# ── Summary report CSV ────────────────────────────────────────────────────────
summary = df.groupby("Department").agg(
    Total_Students=("Name","count"),
    Pass_Count=("Pass/Fail", lambda x: (x=="Pass").sum()),
    Avg_Percentage=("Percentage","mean"),
    Top_Score=("Percentage","max")
).round(2)
summary["Pass_Rate_%"] = (summary["Pass_Count"] / summary["Total_Students"] * 100).round(1)
summary.to_csv("output/department_summary.csv")
print("✅ Summary report saved → output/department_summary.csv")
print("\n🎉 Analysis complete!")
