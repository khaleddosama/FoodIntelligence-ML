# Food Intelligence ML

An integrated Machine Learning project that combines food price prediction, fruit image classification, and spam message detection in one desktop application.

The project demonstrates how different Machine Learning techniques can be applied to real-world problems involving numerical, image, and text data.

## Project Overview

**Food Intelligence ML** consists of three independent Machine Learning modules integrated into a single graphical user interface (GUI):

1. **Food Price Prediction:** Predicts food prices using numerical data and regression algorithms.
2. **Food Image Classification:** Classifies fruit images into five different categories using image processing and classification algorithms.
3. **Spam Message Detection:** Identifies whether a text message is Spam or Ham using Natural Language Processing (NLP).

The application provides a unified dashboard where users can access each module without needing to train the models again.

## Project Objectives

- Apply different Machine Learning algorithms to different data types.
- Understand and implement regression, classification, and clustering techniques.
- Perform data preprocessing and feature extraction.
- Train, evaluate, and compare multiple Machine Learning models.
- Save trained models and reuse them for predictions.
- Integrate the models into a user-friendly desktop application.

## Project Modules

### 1. Food Price Prediction

**Objective:** Predict food prices using historical market data.

**Dataset:** World Food Programme (WFP) food price data, using the India subset.

**Machine Learning Algorithms:**
- Linear Regression
- K-Nearest Neighbors (KNN) Regressor

**Workflow:**
1. Load and explore the dataset.
2. Perform data cleaning and preprocessing.
3. Analyze the data using Exploratory Data Analysis (EDA).
4. Prepare the features and target variable.
5. Train Linear Regression and KNN Regression models.
6. Evaluate and compare model performance.
7. Save the trained model and preprocessing objects for future predictions.

**Evaluation Metrics:**
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

**Model Results:**

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 9.6284 | 14.9058 | 0.9037 |
| KNN Regressor (k=5) | 3.7977 | 7.7191 | 0.9742 |

**Best Model:** KNN Regressor, based on the reported evaluation results.

### 2. Food Image Classification

**Objective:** Classify fruit images into five categories.

**Dataset:** A selected subset of the Fruits-360 dataset.

**Classes:**
- Apple
- Avocado
- Banana
- Orange
- Pear

**Dataset Distribution:**

The dataset contains 4,000 images:

| Split | Images per Class | Total Images |
|---|---:|---:|
| Training | 560 | 2,800 |
| Validation | 120 | 600 |
| Testing | 120 | 600 |
| **Total** | **800** | **4,000** |

**Image Preprocessing and Feature Extraction:**
- Resize and pad images to 100 × 100 pixels.
- Convert images to grayscale.
- Extract Histogram of Oriented Gradients (HOG) features.
- Apply feature scaling where required by the model pipeline.

**Machine Learning Algorithms:**

**Supervised Learning:**
- Logistic Regression
- K-Nearest Neighbors (KNN) Classifier

**Unsupervised Learning:**
- K-Means Clustering

**Evaluation Metrics:**
- Accuracy
- Precision
- Recall
- F1-Score
- Silhouette Score
- Adjusted Rand Index (ARI)
- Normalized Mutual Information (NMI)

**Classification Results:**

| Metric | Logistic Regression | KNN |
|---|---:|---:|
| Cross-Validation Accuracy | 96.14% | 92.86% |
| Validation Accuracy | 95.33% | 92.67% |
| Test Accuracy | 96.00% | 94.17% |
| Macro Precision | 96.00% | 94.79% |
| Macro Recall | 96.00% | 94.17% |
| Macro F1-Score | 95.99% | 94.09% |

**Clustering Results:**

| Metric | K-Means |
|---|---:|
| Silhouette Score | 0.0821 |
| Adjusted Rand Index (ARI) | 0.1635 |
| Normalized Mutual Information (NMI) | 0.3255 |

**Best Classification Model:** Logistic Regression, based on the reported test accuracy.

### 3. Spam Message Detection

**Objective:** Classify text messages as Spam or Ham using Natural Language Processing (NLP) and Machine Learning algorithms.

**Dataset:** SMS Spam Collection dataset.

**NLP Preprocessing Workflow:**
1. Load the SMS dataset.
2. Convert text messages to lowercase.
3. Remove HTML tags, digits, and punctuation.
4. Remove unnecessary characters and English stopwords.
5. Apply Porter Stemming.
6. Convert text into numerical features using a saved vectorizer.

**Machine Learning Algorithms:**
- Logistic Regression
- Linear Support Vector Machine (Linear SVM)

**Evaluation Metrics:**
- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

**Test Dataset:**

The evaluation was performed on 761 messages:
- Ham: 673 messages.
- Spam: 88 messages.

**Model Evaluation Results:**

| Metric | Logistic Regression | Linear SVM |
|---|---:|---:|
| Accuracy | 97.90% | 97.50% |
| Ham Precision | 98.10% | 97.95% |
| Ham Recall | 99.55% | 99.26% |
| Ham F1-Score | 98.82% | 98.60% |
| Spam Precision | 96.15% | 93.67% |
| Spam Recall | 85.23% | 84.09% |
| Spam F1-Score | 90.36% | 88.62% |
| Macro F1-Score | 94.59% | 93.61% |
| Weighted F1-Score | 97.84% | 97.44% |

**Confusion Matrix Results:**

| Model | True Negatives | False Positives | False Negatives | True Positives |
|---|---:|---:|---:|---:|
| Logistic Regression | 670 | 3 | 13 | 75 |
| Linear SVM | 668 | 5 | 14 | 74 |

**Best Model:** Logistic Regression achieved the best overall performance, with 97.90% accuracy and a 90.36% Spam F1-Score.

**Prediction Output:**
- Spam
- Ham

The trained models and text vectorizer are saved and reused by the desktop application to classify new messages without retraining.

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib / Seaborn | Data visualization |
| Scikit-learn | Machine Learning algorithms and evaluation |
| OpenCV / Scikit-image | Image processing and HOG feature extraction |
| NLTK | Natural Language Processing |
| Joblib / Pickle | Saving and loading trained models |
| Tkinter | Desktop GUI development |
| Git & GitHub | Version control and project collaboration |

## Project Structure

```text
FoodIntelligence-ML/
│
├── food_price_prediction/
│   ├── data/
│   ├── notebooks/
│   ├── models/
│   ├── results/
│   └── src/
│
├── food_image_classification/
│   ├── data/
│   ├── notebooks/
│   ├── models/
│   ├── results/
│   │   └── metrics/
│   ├── src/
│   └── predict.py
│
├── SpamDetector/
│   ├── data/
│   ├── models/
│   ├── notebooks/
│   ├── results/
│   └── predict.py
│
├── app/
│   ├── main.py
│   └── panels/
│
├── reports/
│
├── requirements_image.txt
├── requirements_numeric.txt
├── requirements_spam.txt
├── Setup.bat
├── Run_Dashboard.bat
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11 (including Tcl/Tk support)
- Git installed on your system.
- Windows operating system for running the provided batch scripts.

### 1. Clone the Repository

```bash
git clone https://github.com/khaleddosama/FoodIntelligence-ML.git
```

Navigate to the project directory:

```bash
cd FoodIntelligence-ML
```

### 2. Set Up the Environment

Run the setup script:

```bash
Setup.bat
```

This script prepares the project environments and installs the required dependencies.

### 3. Run the Application

After completing the setup, run:

```bash
Run_Dashboard.bat
```

The Food Intelligence dashboard will open, allowing you to navigate between the three Machine Learning modules.

## Using the Application

The desktop application provides a unified dashboard with three main modules:

### Food Price Prediction
Users can enter the required input features and receive a predicted food price using the trained regression model.

### Food Image Classification
Users can select a fruit image and receive the predicted fruit category.

### Spam Message Detection
Users can enter a text message and receive a prediction indicating whether the message is Spam or Ham.

## Model Saving and Reusability

The project saves trained Machine Learning models and preprocessing components so that the application can load and reuse them.

This approach provides several benefits:

- Avoids retraining models every time the application starts.
- Reduces prediction time.
- Keeps training and prediction workflows separate.
- Makes the application easier to use.

## Evaluation and Results

The project evaluates its models using metrics appropriate for each Machine Learning task:

- **Regression:** MAE, RMSE, and R².
- **Image Classification:** Accuracy, Precision, Recall, and F1-Score.
- **Clustering:** Silhouette Score, ARI, and NMI.
- **Text Classification:** Classification performance for Logistic Regression and Linear SVM.

The numerical and image classification modules include saved evaluation results for model comparison.

## Future Improvements

- Improve model performance through additional feature engineering and hyperparameter tuning.
- Expand the fruit image dataset with more categories.
- Improve clustering performance and analyze cluster assignments.
- Add more detailed evaluation visualizations.
- Enhance the GUI design and user experience.
- Support additional food categories and datasets.
- Improve model deployment and portability across different operating systems.

## Team Project

This project was developed as a collaborative Machine Learning project, combining multiple algorithms and data-processing techniques into one integrated application.

Each module demonstrates a different application of Machine Learning, from numerical prediction to image recognition and text classification.

---

**Food Intelligence ML — Applying Machine Learning to Real-World Food and Text Data.**
