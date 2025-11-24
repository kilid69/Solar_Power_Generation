# Solar Plant Power Prediction Dashboard

A real-time monitoring dashboard that visualizes solar power generation predictions against actual measurements, with live updates every few seconds. Built with FastAPI backend and Dash frontend.

## ✨ Features

- **⚡ Real-time Visualization**: Auto-updating time series chart refreshes every 5-60 seconds (by user's choice)
- **📊 Prediction vs Actual**: Direct comparison of model predictions with ground truth labels
- **🔄 Live Data Streaming**: Simultaneous display of predicted and actual power output
- **📡 FastAPI Integration**: High-performance RESTful API for serving ML predictions
- **🎛️ Interactive Controls**: Dash-based web interface with customizable time windows
- **📈 Performance Metrics**: Real-time MAE and RMSE calculations (Not added yet)

## 🏗️ Architecture

```
┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐
│   Data Source   │─────▶│   FastAPI       │─────▶│     Dash       │
│   (Sensor/CSV)  │      │   (Predictions) │      │   (Dashboard)   │
└─────────────────┘      └─────────────────┘      └─────────────────┘
        │                        │                          │
        └────────────────────────┴──────────────────────────┘
                  HTTP Polling every N seconds
```

## 🛠️ Tech Stack

- **Backend**: FastAPI, Uvicorn, Pydantic
- **Frontend**: Dash, Plotly.js, Dash Bootstrap Components
- **ML/AI**: scikit-learn
- **Data Processing**: Pandas, NumPy
- **Environment**: Python 3.12+

## 📁 Project Structure

```
solar-prediction-dashboard/
├── app/
│   ├── main.py                # FastAPI application
│   ├── schemas.py             # Input and Output Schemas
│   ├── ml/
│   │    └── predictor.py      # ML model inference
│   └── model_artifacts/*      # ML model artifacts 
│ 
├── dashboard/
│   ├── app.py                 # Dash application
│   ├── solar_plant/
│   │    ├── power_prediction/* # Dashboard callbacks and layout
│   │    ├── callbacks.py       # Tab change handling
│   │    └── layout.py          # Tabs and content layout
│   └── src/
│       └── layout.py          # Dashboard main skeleton (Feedback form and sidebar)
│
├── data/*                     # CSV data downloaded from kaggle
├── mlruns/*                   # Trained models (ignored)
├── requirements.txt
├── data_analysis.ipynb        # preprocessing and model training
└── README.md
```

## 📸 Screenshots

![Live Dashboard](dashboard/assets/img/Dashboard-screenshot.png)
*Real-time prediction vs actual power output with 5-second updates*

## 🙏 Acknowledgments

- Solar Power Generation data from: 
https://www.kaggle.com/datasets/anikannal/solar-power-generation-data
