# 🚢 Titanic Survival Predictor

A Machine Learning web application that predicts the probability of survival of a Titanic passenger based on details such as passenger class, sex, age, and ticket fare.

The project uses a **Decision Tree Classifier** trained on the Titanic dataset and a **Streamlit** interface to make predictions interactively.

## 🌐 Live Demo

**[Click here to try the Titanic Survival Predictor](https://interncircle-project-05-titanic-survival-predictor-vmsfhf2yase.streamlit.app/)**

> Replace `YOUR_STREAMLIT_APP_URL` with your actual Streamlit deployment URL.

## 🎯 Project Objective

The objective of this project is to build and deploy a beginner-friendly Machine Learning classification model that predicts whether a passenger would have survived the Titanic disaster.

## 🛠️ Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

## 📊 Dataset

The project uses the Titanic dataset available through Seaborn.

The dataset contains passenger information, including:

- Passenger class (`pclass`)
- Sex (`sex`)
- Age (`age`)
- Ticket fare (`fare`)
- Survival status (`survived`)

After removing rows with missing values, **714 records** were used for model training and evaluation.

## 🤖 Machine Learning Model

A **Decision Tree Classifier** was used for this binary classification task.

### Model Configuration

- Algorithm: Decision Tree Classifier
- Maximum depth: 4
- Random state: 42
- Training samples: 571
- Testing samples: 143

### Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 79.7% |
| True Negatives | 72 |
| False Positives | 13 |
| False Negatives | 16 |
| True Positives | 42 |

### Feature Importance

| Feature | Importance |
|---|---:|
| Sex | 54.51% |
| Passenger Class | 23.50% |
| Age | 13.76% |
| Fare | 8.24% |

## ⚙️ How the Application Works

1. The user enters passenger details.
2. The application converts the selected sex into a numerical value.
3. The input is organized into a Pandas DataFrame.
4. The trained model loads from `model.joblib`.
5. The model calculates the probability of survival.
6. The application displays the estimated survival probability.

## 📁 Project Structure

```text
InternCircle-Project-05-Titanic-Survival-Predictor/
│
├── app.py
├── model.joblib
├── requirements.txt
└── README.md
```

## 💻 Run Locally

Follow these steps to run the application on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/adityanandan21/InternCircle-Project-05-Titanic-Survival-Predictor.git
```

**2. Navigate to the project folder**

```bash
cd InternCircle-Project-05-Titanic-Survival-Predictor
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## ⚠️ Disclaimer

This project is developed for educational purposes as part of an introductory Machine Learning project. Predictions are based on historical Titanic passenger data and should not be considered real-world predictions.

## 👨‍💻 Author

**Aditya Nandan**

Computer Science Engineering Student

GitHub: [@adityanandan21](https://github.com/adityanandan21)

---

⭐ If you found this project interesting, feel free to explore the repository!
