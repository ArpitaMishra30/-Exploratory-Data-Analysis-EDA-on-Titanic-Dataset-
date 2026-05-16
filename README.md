# Titanic Dataset Exploratory Data Analysis (EDA)

## Project Overview

This project performs Exploratory Data Analysis (EDA) on the Titanic dataset using Python in Visual Studio Code (VS Code).

The main objective of this project is to analyze the Titanic dataset, clean missing data, visualize important patterns, and understand relationships between different features that affected passenger survival.

The project uses Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn for data analysis and visualization.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

---

## Project Structure

```text
Titanic-EDA-Project/
│
├── data/
│   └── titanic.csv
│
├── images/
│   ├── survival_count.png
│   ├── age_distribution.png
│   ├── fare_distribution.png
│   ├── heatmap.png
│   ├── survival_by_gender.png
│   └── survival_by_class.png
│
├── src/
│   └── eda_analysis.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Dataset Information

The Titanic dataset contains passenger information such as:

- Passenger class
- Gender
- Age
- Fare
- Embarked location
- Survival status

The dataset is loaded using Seaborn's built-in Titanic dataset.

---

## Installation

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-link>
```

### Step 2: Open Project in VS Code

Open the project folder using Visual Studio Code.

### Step 3: Install Required Libraries

Open terminal in VS Code and run:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the following command in the VS Code terminal:

```bash
python src/eda_analysis.py
```

After execution:

- Dataset file will be stored inside the `data/` folder
- Visualization graphs will be stored inside the `images/` folder

---

## Exploratory Data Analysis Steps

### 1. Data Loading

- Loaded Titanic dataset using Seaborn

### 2. Data Inspection

- Viewed first few rows of the dataset
- Checked dataset information
- Generated statistical summary

### 3. Missing Value Analysis

- Identified missing values
- Filled missing age values using median
- Filled missing embarked values using mode
- Removed deck column due to excessive null values

### 4. Data Visualization

Generated visualizations include:

- Survival Count Plot
- Age Distribution Histogram
- Fare Distribution Histogram
- Correlation Heatmap
- Survival by Gender Plot
- Survival by Passenger Class Plot

### 5. Feature Relationship Analysis

- Analyzed relationship between gender and survival
- Analyzed relationship between passenger class and survival
- Examined correlations between numerical features

---

## Output

All generated graphs are automatically saved inside the `images/` folder.

Example outputs:

- `survival_count.png`
- `heatmap.png`
- `survival_by_gender.png`

---

## Key Insights

- Female passengers had a higher survival rate than male passengers.
- First-class passengers had better survival chances.
- Fare values showed the presence of outliers.
- Most passengers were between 20 and 40 years old.
- Passenger class strongly influenced survival probability.

---

## Conclusion

This project demonstrates the complete workflow of Exploratory Data Analysis (EDA) using Python.

The project includes:

- Data cleaning
- Missing value handling
- Statistical analysis
- Data visualization
- Feature relationship analysis

This analysis helps in understanding important patterns and trends in the Titanic dataset.

---

## Future Improvements

Possible future enhancements:

- Add machine learning models
- Perform feature engineering
- Create interactive dashboards
- Deploy project using Streamlit
#Author
Arpita Mishra
