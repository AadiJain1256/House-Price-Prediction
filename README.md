# 🏠 House Price Prediction Using Machine Learning

A Machine Learning project that predicts median house prices using the California Housing Dataset. This project demonstrates the complete machine learning workflow, including Exploratory Data Analysis (EDA), data preprocessing, model training, evaluation, and deployment through a Streamlit web application.

<p align="center">
  <a href="https://house-price-prediction-aj.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Streamlit-red?style=for-the-badge&logo=streamlit" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?style=for-the-badge&logo=scikitlearn" />
</p>

---

## 📌 Project Overview

The objective of this project is to develop a machine learning regression model capable of predicting median house values based on various geographical, demographic, and housing-related features.

The project explores different regression algorithms and evaluates their performance to understand how different models learn patterns from housing data.

**Project Type:** Supervised Machine Learning – Regression

**Dataset:** California Housing Dataset

**Target Variable:** `median_house_value`

---

## 🎯 Objectives

- Understand and analyze the California Housing Dataset.
- Perform Exploratory Data Analysis (EDA).
- Handle missing values and preprocess data.
- Apply categorical encoding using One-Hot Encoding.
- Implement different regression algorithms.
- Evaluate model performance using Mean Absolute Error (MAE).
- Apply Cross-Validation for model evaluation.
- Deploy the trained model using Streamlit.

---

## 🛠️ Technologies & Libraries Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Scikit-learn | Machine learning and preprocessing |
| Streamlit | Web application development |
| Pickle | Model serialization |

---

## 📊 Dataset Description

The project uses the California Housing Dataset.

The dataset contains **16,512 records and 9 input features**, along with the target variable.

### Features

| Feature | Description |
|---|---|
| longitude | Geographic longitude of the district |
| latitude | Geographic latitude of the district |
| housing_median_age | Median age of houses |
| total_rooms | Total number of rooms |
| total_bedrooms | Total number of bedrooms |
| population | Population of the district |
| households | Number of households |
| median_income | Median household income |
| ocean_proximity | Proximity of the district to the ocean |

**Target Variable:** `median_house_value`

The target represents the median house value for a particular district.

---

## ⚙️ Project Workflow

### 1. Exploratory Data Analysis (EDA)

Performed initial data analysis to understand the dataset.

- Examined dataset dimensions and data types.
- Generated statistical summaries.
- Identified missing values.
- Analyzed feature distributions using histograms.
- Visualized geographical patterns using latitude and longitude.
- Studied correlations between numerical features.

### 2. Data Preprocessing

Prepared the dataset for machine learning.

- Separated input features (X) and target variable (y).
- Split the dataset into training and testing sets.
- Handled missing values.
- Separated numerical and categorical features.
- Applied One-Hot Encoding to the `ocean_proximity` feature.
- Prepared the transformed dataset for model training.

### 3. Model Development

Implemented and evaluated different regression approaches.

**Models explored:**

- Linear Regression
- Decision Tree Regression
- Decision Tree Regression with different maximum depths.

Experimented with different Decision Tree depths to understand the relationship between model complexity and prediction error.

### 4. Model Evaluation

Evaluated model performance using:

- Mean Absolute Error (MAE)
- Training Error
- Testing Error
- 5-Fold Cross-Validation

Cross-validation was used to understand model performance across different subsets of the training data.

---

## 📈 Model Performance

### Training and Testing MAE

The following table presents the recorded experimental results.

| Model | Training MAE | Testing MAE |
|---|---:|---:|
| Linear Regression | $49,594.84 | $50,670.49 |
| Decision Tree (Unrestricted) | $0.00 | $43,631.17 |
| Decision Tree (Max Depth = 10) | $32,917 | $40,566 |
| Decision Tree (Max Depth = 5) | $49,277 | $50,295 |
| Decision Tree (Max Depth = 1) | $74,274 | $75,237 |

### Cross-Validation Results

5-Fold Cross-Validation was performed to compare model performance.

| Model | Cross-Validation MAE |
|---|---:|
| Linear Regression | $49,664.68 |
| Decision Tree (Max Depth = 5) | $50,094.91 |
| Decision Tree (Max Depth = 10) | $41,925.87 |

### Key Observations

- The unrestricted Decision Tree achieved zero training error, indicating overfitting.
- Limiting the maximum depth helped control model complexity.
- The Decision Tree with a maximum depth of 10 achieved the lowest recorded testing MAE among the evaluated models.
- Cross-validation provided additional insight into model generalization.

**Evaluation Note:** The recorded cross-validation experiment used preprocessing performed before cross-validation. A preprocessing pipeline fitted independently within each fold would provide a more reliable, leakage-safe evaluation.

---

## 🌐 Live Deployment

The trained machine learning model is deployed using Streamlit.

The web application provides an interface for users to interact with the house price prediction model.

### 🚀 Try the Application

**[Click Here to Access the Live Application](https://house-price-prediction-aj.streamlit.app/)**

---

## 💻 Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/AadiJain1256/House-Price-Prediction.git
```

### Step 2: Navigate to the Project Directory

```bash
cd House-Price-Prediction
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

---

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── .devcontainer/
│
├── app.py
│
├── columns.json
│
├── README.md
│
└── Other project files and model artifacts
```

---

## 🔮 Future Improvements

- Experiment with additional regression algorithms.
- Implement Random Forest and other ensemble techniques.
- Perform systematic hyperparameter tuning.
- Improve model performance through feature engineering.
- Implement leakage-safe preprocessing pipelines.
- Compare models using RMSE, MAE, and R².
- Improve the user interface and prediction experience.

---

## 📚 References

1. [Scikit-learn Documentation](https://scikit-learn.org/stable/)
2. [Pandas Documentation](https://pandas.pydata.org/docs/)
3. [NumPy Documentation](https://numpy.org/doc/)
4. [Matplotlib Documentation](https://matplotlib.org/stable/index.html)
5. [Seaborn Documentation](https://seaborn.pydata.org/)
6. [Streamlit Documentation](https://docs.streamlit.io/)
7. [Python Documentation](https://docs.python.org/3/)

---

## 👨‍💻 Author

**Aadi Jain**

B.Tech – Computer Science and Engineering (AI)

GitHub: [AadiJain1256](https://github.com/AadiJain1256)

---

<p align="center">
  If you found this project interesting, consider giving it a ⭐ on GitHub!
</p>
