
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Create output folder
output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv("marksheet.csv")

print("STUDENT MARKS ANALYSIS")
print("-" * 40)

# Display dataset information
print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

# Calculate total marks
subjects = ["Science", "English", "History", "Maths"]
df["Total_Marks"] = df[subjects].sum(axis=1)

# Calculate average marks
df["Average_Marks"] = df[subjects].mean(axis=1)

# Statistical analysis
print("\nSubject-wise Average:")
print(df[subjects].mean())

print("\nHighest Total Marks:")
print(df["Total_Marks"].max())

print("\nLowest Total Marks:")
print(df["Total_Marks"].min())

print("\nMean:", df["Total_Marks"].mean())
print("Median:", df["Total_Marks"].median())
print("Standard Deviation:", df["Total_Marks"].std())

# 1. Bar Chart - Subject-wise Average
avg_marks = df[subjects].mean()
avg_marks.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.xlabel("Subjects")
plt.tight_layout()
plt.savefig(output_dir / "1_bar_chart.png")
plt.close()

# 2. Histogram - Total Marks
plt.hist(df["Total_Marks"], bins=10,
         color="lightgreen", edgecolor="black")
plt.title("Distribution of Total Marks")
plt.xlabel("Total Marks")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(output_dir / "2_histogram.png")
plt.close()

# 3. Boxplot - Subject Marks
sns.boxplot(data=df[subjects])
plt.title("Marks Spread per Subject")
plt.tight_layout()
plt.savefig(output_dir / "3_boxplot.png")
plt.close()

# 4. Pie Chart - Gender Distribution
df["Gender"].value_counts().plot(
    kind="pie", autopct="%1.1f%%",
    colors=["pink", "lightblue"]
)
plt.title("Gender Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(output_dir / "4_pie_chart.png")
plt.close()

# 5. Heatmap - Subject Correlation
sns.heatmap(df[subjects].corr(),
            annot=True, cmap="coolwarm")
plt.title("Subject Correlation Heatmap")
plt.tight_layout()
plt.savefig(output_dir / "5_heatmap.png")
plt.close()

# 6. Scatter Plot - Age vs Total Marks
sns.scatterplot(
    x="Age", y="Total_Marks",
    data=df, hue="Gender"
)
plt.title("Total Marks vs Age")
plt.tight_layout()
plt.savefig(output_dir / "6_scatter_plot.png")
plt.close()

# 7. Grouped Bar Chart - Gender-wise Average
gender_avg = df.groupby("Gender")[subjects].mean()
gender_avg.plot(kind="bar")
plt.title("Average Marks by Gender")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig(output_dir / "7_grouped_bar.png")
plt.close()

# 8. Stacked Bar Chart - Section-wise Average
section_avg = df.groupby("Section")[subjects].mean()
section_avg.plot(kind="bar", stacked=True)
plt.title("Section-wise Average Marks")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig(output_dir / "8_stacked_bar.png")
plt.close()

# Save updated dataset
df.to_csv(output_dir / "analyzed_marksheet.csv", index=False)

print("\nAnalysis completed successfully!")
print("Total Records Analyzed:", len(df))
print("8 visualizations saved in outputs folder.")
