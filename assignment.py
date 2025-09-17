# assignment.py
"""
Assignment: Data Analysis and Visualization with Pandas and Matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------
# Task 1: Load and Explore the Dataset
# ---------------------------------------

try:
    # Load dataset (Iris dataset from seaborn for convenience)
    df = sns.load_dataset("iris")
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    print("Error: Dataset file not found. Please check the path.")
    exit()
except Exception as e:
    print(f"An error occurred while loading the dataset: {e}")
    exit()

# Display first 5 rows
print("First 5 rows of the dataset:")
print(df.head(), "\n")

# Explore structure
print("Dataset Info:")
print(df.info(), "\n")

# Check missing values
print("Missing values in each column:")
print(df.isnull().sum(), "\n")

# Clean data (drop missing values if any)
df = df.dropna()

# ---------------------------------------
# Task 2: Basic Data Analysis
# ---------------------------------------

# Basic statistics
print("Statistical summary:")
print(df.describe(), "\n")

# Group by species and compute mean of numerical columns
grouped = df.groupby("species").mean(numeric_only=True)
print("Mean values grouped by species:")
print(grouped, "\n")

# Observation (example)
print("Observation: Setosa generally has smaller petal dimensions compared to Virginica and Versicolor.\n")

# ---------------------------------------
# Task 3: Data Visualization
# ---------------------------------------

# Set seaborn style
sns.set(style="whitegrid")

# 1. Line chart (simulate a time-series trend with index)
plt.figure(figsize=(8, 5))
df["sepal_length"].plot(kind="line", title="Sepal Length Trend Over Index")
plt.xlabel("Index")
plt.ylabel("Sepal Length")
plt.savefig("line_chart.png")
plt.show()

# 2. Bar chart (average petal length per species)
plt.figure(figsize=(8, 5))
sns.barplot(x="species", y="petal_length", data=df, estimator="mean")
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length")
plt.savefig("bar_chart.png")
plt.show()

# 3. Histogram of sepal width
plt.figure(figsize=(8, 5))
plt.hist(df["sepal_width"], bins=15, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.show()

# 4. Scatter plot (sepal length vs petal length)
plt.figure(figsize=(8, 5))
sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df, palette="Set1")
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.legend(title="Species")
plt.savefig("scatter_plot.png")
plt.show()

print("All tasks completed successfully. Plots saved as PNG files.")
