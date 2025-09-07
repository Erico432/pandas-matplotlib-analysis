# Analyzing Data with Pandas and Visualizing Results with Matplotlib

## 📌 Objective
This assignment demonstrates how to:
- Load and analyze a dataset using **Pandas**.
- Perform basic data exploration and cleaning.
- Compute summary statistics and group-based insights.
- Visualize the dataset using **Matplotlib** (with Seaborn for styling).

The dataset used is the **Iris dataset**, a classic dataset in machine learning, loaded directly from `sklearn.datasets`.

---

## 🛠️ Libraries Used
- **pandas** → for data manipulation and analysis  
- **matplotlib** → for creating plots and charts  
- **seaborn** → for styling and statistical visualizations  
- **sklearn.datasets** → to load the Iris dataset  

---

## 📂 Code Workflow

### 🔹 Task 1: Load and Explore the Dataset
1. Load the Iris dataset using `load_iris()` from sklearn.
2. Convert it into a Pandas DataFrame.
3. Add the `species` column (mapping numeric target values to species names).
4. Explore the dataset with:
   - `.head()` → view first rows
   - `.info()` → check column types
   - `.isnull().sum()` → check missing values
5. Clean the dataset (drop or fill missing values if any).

---

### 🔹 Task 2: Basic Data Analysis
1. Compute statistical summaries using `.describe()`.
2. Perform a group analysis using `.groupby("species").mean()`.
3. Identify insights, e.g., **Virginica flowers have the largest petal dimensions**.

---

### 🔹 Task 3: Data Visualization
Created 4 different plots:

1. **Line Chart**  
   - Shows the trend of Sepal Length across dataset samples.  
   - Uses `plt.plot()`.

2. **Bar Chart**  
   - Compares average Petal Length for each species.  
   - Uses `sns.barplot()` for clearer visualization.

3. **Histogram**  
   - Displays the distribution of Sepal Width.  
   - Uses `plt.hist()`.

4. **Scatter Plot**  
   - Visualizes the relationship between Sepal Length and Petal Length.  
   - Uses `sns.scatterplot()`, with colors for each species.

All plots include **titles, axis labels, and legends** for readability.

---

## 📊 Example Insights
- **Setosa** flowers tend to have smaller petals but wider sepals.  
- **Virginica** flowers have the largest petals.  
- The scatter plot shows clear species separation based on petal size.  

---

## 🧾 Error Handling
- Try/Except blocks are used when loading data.  
- Handles possible issues like file not found or incorrect dataset structure.  

---

## ▶️ How to Run
1. Install required libraries:
   ```bash
   pip install pandas matplotlib seaborn scikit-learn
