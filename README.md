# 🌾 Crop Recommendation System

A machine learning-powered web application that recommends the most suitable crop to cultivate based on soil nutrients and environmental conditions. Built with **scikit-learn** for the ML pipeline and **Flask** for the web interface.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black)
![scikit--learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Overview

Choosing the right crop for a given soil and climate condition is one of the most important decisions a farmer makes. This project uses supervised machine learning to analyze **7 key parameters** — Nitrogen, Phosphorus, Potassium, Temperature, Humidity, Soil pH, and Rainfall — and predicts the best crop out of **22 possible crops**.

The trained model is served through a simple, responsive Flask web app where users can enter their soil/environmental readings and instantly get a crop recommendation.

---

## ✨ Features

- 🔍 Predicts the best crop from 7 input parameters
- 🌱 Supports 22 different crops (Rice, Maize, Cotton, Coffee, Mango, and more)
- ✅ Input validation with realistic agronomic ranges
- 🎨 Clean, responsive Bootstrap 5 UI
- 📋 Dedicated "Crop List" page showcasing all supported crops
- ⚡ Fast inference using a pre-trained, pickled model

---

## 🧠 Machine Learning Approach

The model was trained and evaluated in [`Crop_Recommendation_Using_Machine_Learning.ipynb`](./Crop_Recommendation_Using_Machine_Learning.ipynb) using the **Crop Recommendation Dataset**.

### Workflow
1. Data cleaning & exploratory data analysis (null checks, duplicates, correlation heatmap, distribution plots)
2. Label encoding of the 22 crop classes
3. Feature/target split and train-test split (80/20)
4. Feature scaling with `MinMaxScaler` followed by `StandardScaler`
5. Training and comparing 10 classification algorithms
6. Selecting the best-performing model and exporting it with `pickle`

### Model Comparison

| Model | Accuracy |
|---|---|
| **GaussianNB** | **99.5%** |
| RandomForestClassifier ✅ (selected) | 99.3% |
| BaggingClassifier | 99.1% |
| DecisionTreeClassifier | 98.9% |
| GradientBoostingClassifier | 98.2% |
| SVC | 96.8% |
| LogisticRegression | 96.4% |
| KNeighborsClassifier | 95.9% |
| ExtraTreeClassifier | 90.5% |
| AdaBoostClassifier | 14.5% |

**Random Forest** was chosen as the production model for its strong accuracy and robustness against overfitting, and exported as:
- `model.pkl` — trained RandomForestClassifier
- `minmaxscaler.pkl` — fitted MinMaxScaler
- `standscaler.pkl` — fitted StandardScaler

---

## 🗂️ Project Structure

```
crop-recommendation-system/
│
├── app.py                                      # Flask application
├── Crop_Recommendation_Using_Machine_Learning.ipynb   # Model training notebook
├── model.pkl                                   # Trained RandomForest model
├── minmaxscaler.pkl                            # MinMaxScaler object
├── standscaler.pkl                             # StandardScaler object
├── Crop_recommendation.csv                     # Dataset
│
├── templates/
│   ├── index.html                              # Home page (input form + result)
│   └── crops.html                              # Supported crops gallery
│
├── static/
│   ├── style.css                               # Custom styling
│   └── *.png                                   # Crop images
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/umair1405/crop-recommdation.git
   cd crop-recommdation
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask numpy scikit-learn pandas
   ```

4. **Run the app**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://127.0.0.1:5000/
   ```

---

## 🖥️ Usage

1. Navigate to the home page.
2. Enter the following soil/environmental readings:

   | Parameter | Valid Range |
   |---|---|
   | Nitrogen (N) | 0 – 140 mg/kg |
   | Phosphorus (P) | 5 – 145 mg/kg |
   | Potassium (K) | 5 – 300 mg/kg |
   | Temperature | 10°C – 40°C |
   | Humidity | 20% – 95% |
   | Soil pH | 4.5 – 9.0 |
   | Rainfall | 20 – 300 mm |

3. Click **"Get Recommendation"**.
4. View the recommended crop along with its image.
5. Browse all supported crops on the **Crop List** page.

---

## 🌾 Supported Crops

Rice, Maize, Jute, Cotton, Coconut, Papaya, Orange, Apple, Muskmelon, Watermelon, Grapes, Mango, Banana, Pomegranate, Lentil, Blackgram, Mungbean, Mothbeans, Pigeonpeas, Kidneybeans, Chickpea, Coffee

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Flask (Python) |
| ML/Data | scikit-learn, pandas, NumPy |
| Frontend | HTML5, Bootstrap 5, CSS3 |
| Model Persistence | Pickle |

---

## 🔮 Future Improvements

- [ ] Deploy to a live platform (Render / Railway / Heroku)
- [ ] Add a REST API endpoint (JSON) for programmatic access
- [ ] Add confidence score / top-3 crop suggestions instead of a single prediction
- [ ] Integrate real-time weather API for auto-filling temperature/humidity/rainfall
- [ ] Add unit tests for input validation and prediction pipeline

---

## 📄 License

This project is licensed under the MIT License — feel free to use and modify it for your own learning or projects.

---

## 🙌 Acknowledgements

- Dataset: [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset)
- Built with [Flask](https://flask.palletsprojects.com/) and [scikit-learn](https://scikit-learn.org/)

---

### 🔗 Repository
[github.com/umair1405/crop-recommdation](https://github.com/umair1405/crop-recommdation)
