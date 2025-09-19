# ==========================================================
# Data Analysis Script (Text-based dataset: sampledata.csv)
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================================
# Task 1: Load and Explore the Dataset
# ==========================================================

try:
    if not os.path.exists("sampledata.csv"):
        raise FileNotFoundError("sampledata.csv not found in current directory.")
    
    df = pd.read_csv("sampledata.csv")
    print("✅ Dataset loaded successfully!\n")
    print("First 5 rows:\n", df.head(), "\n")
    print("Info:\n")
    print(df.info(), "\n")
    print("Missing values:\n", df.isnull().sum(), "\n")
    
except Exception as e:
    print("Error:", e)
    exit()

# ==========================================================
# Task 2: Basic Data Analysis
# ==========================================================

categorical_cols = df.select_dtypes(include=["object"]).columns
numerical_cols = df.select_dtypes(include=["number"]).columns

print("\n--- BASIC ANALYSIS ---\n")

if len(numerical_cols) > 0:
    print("Numerical Stats:\n", df[numerical_cols].describe(), "\n")
else:
    print("⚠️ No numerical columns found, skipping numeric stats.\n")

if "journal" in df.columns:
    print("Top Journals:\n", df["journal"].value_counts(), "\n")
if "source_x" in df.columns:
    print("Top Sources:\n", df["source_x"].value_counts(), "\n")

# ==========================================================
# Task 3: Data Visualization (Save as PNG files)
# ==========================================================

sns.set(style="whitegrid", palette="muted")

# 1. Bar chart: Count of papers per journal
if "journal" in df.columns:
    plt.figure(figsize=(8,5))
    df["journal"].value_counts().plot(kind="bar")
    plt.title("Number of Papers per Journal")
    plt.xlabel("Journal")
    plt.ylabel("Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("papers_per_journal.png")
    plt.close()

# 2. Bar chart: Count of papers per source
if "source_x" in df.columns:
    plt.figure(figsize=(8,5))
    df["source_x"].value_counts().plot(kind="bar", color="skyblue")
    plt.title("Number of Papers per Source")
    plt.xlabel("Source")
    plt.ylabel("Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("papers_per_source.png")
    plt.close()

# 3. Histogram: Length of title
if "title" in df.columns:
    plt.figure(figsize=(8,5))
    df["title_length"] = df["title"].apply(len)
    plt.hist(df["title_length"], bins=10, edgecolor="black")
    plt.title("Distribution of Title Lengths")
    plt.xlabel("Title Length (characters)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("title_length_distribution.png")
    plt.close()

# 4. Line chart: Publications over time
if "publish_time" in df.columns:
    plt.figure(figsize=(8,5))
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df.groupby(df["publish_time"].dt.to_period("M")).size().plot(kind="line", marker="o")
    plt.title("Publications Over Time")
    plt.xlabel("Month")
    plt.ylabel("Number of Papers")
    plt.tight_layout()
    plt.savefig("publications_over_time.png")
    plt.close()

print("📊 Plots saved as PNG files in the current folder.")

