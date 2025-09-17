# 📊 Data Analysis and Visualization with Pandas and Matplotlib

## 📌 Objective
This assignment demonstrates:
- Loading and exploring a dataset using **pandas**.
- Performing basic data analysis to extract insights.
- Creating visualizations using **matplotlib** (with Seaborn for styling).

---

## 📂 Files in this Repository
- **assignment.py** → Main Python script containing data loading, analysis, and visualizations.
- **line_chart.png** → Line chart showing Sepal Length trend.
- **bar_chart.png** → Bar chart comparing average Petal Length per species.
- **histogram.png** → Histogram showing distribution of Sepal Width.
- **scatter_plot.png** → Scatter plot showing relationship between Sepal Length and Petal Length.

---

## 📝 Tasks Completed

### Task 1: Load and Explore Dataset
- Loaded the **Iris dataset** (via Seaborn).
- Displayed first few rows with `.head()`.
- Checked dataset structure using `.info()`.
- Identified missing values using `.isnull().sum()`.
- Cleaned dataset by dropping missing values.

### Task 2: Basic Data Analysis
- Computed descriptive statistics using `.describe()`.
- Grouped data by `species` and calculated mean values for numerical columns.
- Observed that **Setosa has smaller petal dimensions compared to Virginica and Versicolor**.

### Task 3: Data Visualization
1. **Line Chart** – Sepal Length trend over index.  
2. **Bar Chart** – Average Petal Length per species.  
3. **Histogram** – Distribution of Sepal Width.  
4. **Scatter Plot** – Relationship between Sepal Length and Petal Length.

---

## 📊 Sample Outputs

### Scatter Plot Example
![scatter_plot](scatter_plot.png)

---

## ⚙️ Requirements
- Python 3.x  
- Libraries:  
  ```bash
  pip install pandas matplotlib seaborn
