# -----------------------------------------------------
# Analyzing Data with Pandas and Visualizing Results
# -----------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# -------------------------------------
# Task 1: Load and Explore the Dataset
# -------------------------------------

try:
    # Load Iris dataset from sklearn
    iris = load_iris(as_frame=True)
    df = iris.frame  # Convert to Pandas DataFrame
    df['species'] = df['target'].map(dict(enumerate(iris.target_names)))  # add species names

    print("✅ Dataset loaded successfully!\n")

    # Display first few rows
    print("First 5 rows of the dataset:")
    print(df.head(), "\n")

    # Info about dataset
    print("Dataset info:")
    print(df.info(), "\n")

    # Check missing values
    print("Missing values in dataset:")
    print(df.isnull().sum(), "\n")

    # Clean dataset (Iris has no missing values, but let's handle generally)
    df = df.dropna()  # or df.fillna(value, inplace=True)

except FileNotFoundError:
    print("❌ Error: Dataset file not found.")
except Exception as e:
    print(f"❌ An error occurred: {e}")


# ---------------------------
# Task 2: Basic Data Analysis
# ---------------------------

print("Statistical Summary:")
print(df.describe(), "\n")

# Group by species and calculate mean of numerical columns
grouped_means = df.groupby("species").mean()
print("Average values by species:")
print(grouped_means, "\n")

# Interesting finding example
print("Observation: On average, Virginica flowers have the largest petal dimensions.\n")


# -----------------------------
# Task 3: Data Visualization
# -----------------------------

# Use Seaborn style for nicer plots
sns.set(style="whitegrid")

# 1. Line Chart (trend of sepal length across samples)
plt.figure(figsize=(8,5))
plt.plot(df.index, df["sepal length (cm)"], label="Sepal Length")
plt.title("Line Chart of Sepal Length over Samples")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar Chart (average petal length per species)
plt.figure(figsize=(7,5))
sns.barplot(x="species", y="petal length (cm)", data=df, estimator="mean", ci=None)
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal width)
plt.figure(figsize=(7,5))
plt.hist(df["sepal width (cm)"], bins=15, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (sepal length vs petal length)
plt.figure(figsize=(7,5))
sns.scatterplot(x="sepal length (cm)", y="petal length (cm)", hue="species", data=df, s=70)
plt.title("Sepal Length vs Petal Length by Species")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()
