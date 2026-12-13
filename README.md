# 👻 Ghost Job Prediction System using AI

## Data Science Semester Project – BS Software Engineering

### 1. Project Overview

The Ghost Job Prediction System is a data science and machine learning project designed to identify job postings that may remain online even when employers are no longer actively hiring.

Ghost jobs waste job seekers' time and effort. This project analyses job posting information and estimates the likelihood that a job posting will remain online after a 35-day observation period.

The system generates a **Ghost Risk Score between 0 and 1**, helping job seekers make more informed decisions when applying for jobs.

### 2. Project Objectives

- Understand and analyse ghost job posting data.
- Perform data cleaning and preprocessing.
- Identify missing values, duplicates, outliers and data-quality issues.
- Perform Exploratory Data Analysis (EDA).
- Analyse job-posting survival patterns using Kaplan–Meier analysis.
- Develop machine learning models to predict job-posting outcomes.
- Prevent data leakage during feature engineering.
- Evaluate model performance using appropriate metrics.
- Develop a simple prediction interface using Gradio.

### 3. Dataset Information

**Dataset Name:** Ghost Job Detection

**Source:** Alion – Hugging Face

**Dataset Link:**  
https://huggingface.co/datasets/alion-io/ghost-job-detection

**Licence:** CC BY 4.0

The dataset contains 20,000 job postings observed on 23 September 2026, with their outcomes observed by 28 October 2026.

Important dataset features include:

- `posting_id`
- `title`
- `role_family`
- `seniority`
- `work_mode`
- `country`
- `employer_size`
- `staffing_agency`
- `ats_platform`
- `still_up_at_outcome`

The target variable is `still_up_at_outcome`:

- **1:** Job posting is still online.
- **0:** Job posting has been closed.

Note: Remaining online is used as a proxy for ghost-job risk and does not prove that a vacancy is fake.

### 4. Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Hugging Face Datasets
- Joblib
- Gradio

### 5. Project Workflow

The project follows these major stages:

1. Dataset Loading
2. Data Understanding
3. Data Cleaning
4. Missing Values and Duplicate Analysis
5. Outlier and Invalid Value Detection
6. Class Imbalance Analysis
7. Data Leakage Assessment
8. Exploratory Data Analysis (EDA)
9. Kaplan–Meier Survival Analysis
10. Feature Engineering
11. Machine Learning Model Development
12. Model Evaluation
13. Ghost Risk Score Prediction
14. Gradio Web Application

### 6. Exploratory Data Analysis

EDA is performed to understand the characteristics and patterns of job postings.

The analysis includes:

- Distribution of still-up and closed job postings.
- Days taken for job postings to close.
- Still-up rates across job categories.
- Numeric feature distributions.
- Most common job titles.
- Employer and recruitment-platform patterns.
- Alion's job-posting verdict distribution.

### 7. Machine Learning Models

The broader project workflow compares the following classification models:

- Dummy Classifier
- Logistic Regression
- Random Forest
- Histogram-based Gradient Boosting
- Tuned Gradient Boosting

Model evaluation includes:

- ROC-AUC
- PR-AUC
- Precision
- Recall
- F1-Score
- Balanced Accuracy
- Brier Score

### 8. Ghost Risk Score

The system categorises predicted risk scores into three levels:

| Risk Level | Score |
|---|---|
| Low Risk | Below 0.50 |
| Medium Risk | 0.50 – 0.75 |
| High Risk | Above 0.75 |

These levels provide a simple indication of estimated risk, not a confirmed judgement about an employer.

### 9. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Asadta/data-science-semester-project.git
```

Navigate to the project directory:

```bash
cd data-science-semester-project
```

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn datasets huggingface_hub joblib gradio
```

### 10. Running the Project

1. Open the Google Colab notebook.
2. Accept the Hugging Face dataset access conditions.
3. Generate a Hugging Face Read Access Token.
4. Configure the token securely in Google Colab using the secret name `HF_TOKEN`.
5. Open the notebook and select **Runtime → Run all**.
6. Execute the analysis cells and review the generated outputs.

**Google Colab Notebook:**

https://colab.research.google.com/drive/10506itoCIxn3d6LWgmhwqTFt5nZK1vWx?usp=sharing

Never upload your Hugging Face access token or other credentials to GitHub.

### 11. Project Limitations

- Still-up status is not proof that a job is fake.
- The dataset contains a limited observation period of 35 days.
- The dataset is weighted towards technology companies and employers using their own recruitment systems.
- The model primarily uses job titles and posting metadata rather than complete job descriptions.
- Results may not generalise to every industry or job platform.

### 12. Future Improvements

- Include complete job descriptions using NLP.
- Explore transformer-based models.
- Implement SHAP-based explanations.
- Use advanced survival-analysis models.
- Monitor model performance using newer datasets.
- Develop an API or browser extension.

### 13. Team Members

**Group Project – BS Software Engineering**

1. Asad Tasleem – Project Lead
2. [Group Member 2 Name]
3. [Group Member 3 Name]

### 14. References

- Alion Ghost Job Detection Dataset: https://huggingface.co/datasets/alion-io/ghost-job-detection
- Scikit-learn Documentation: https://scikit-learn.org/
- Hugging Face Documentation: https://huggingface.co/docs
- Gradio Documentation: https://www.gradio.app/docs

---

**Developed as a Data Science Semester Project.**

National University of Technology (NUTECH)  
Department of Software Engineering.
