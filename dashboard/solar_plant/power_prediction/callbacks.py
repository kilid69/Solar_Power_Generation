import pandas as pd
from solar_plant.power_prediction.data.database import engine
from solar_plant.power_prediction.data.database import SessionLocal
from solar_plant.power_prediction.data.models import SolarData
from solar_plant.power_prediction.data.seed_data import seed_database
from dash import callback, Input, Output, State, no_update
import requests
import plotly.express as px
import plotly.graph_objects as go
import os

dashboard = 'solar-plant-power-prediction'
API_URL = os.getenv("API_URL", "http://api:8000")
DATABASE_URL = os.getenv("DATABASE_URL")
script_dir = os.path.dirname(os.path.abspath(__file__))

# Load data from Postgres
def load_data():
    db = SessionLocal()
    try:
        records = (
            db.query(SolarData)
                .order_by(SolarData.ID) 
                .all()
        )
        # Convert to DataFrame
        df = pd.DataFrame([
            {
                "index": r.ID,
                "DC POWER": r.DC_POWER,
            }
            for r in records
        ])
        return df
    except Exception as e:
        print(f"couldn't load data: {e}")
    finally:
        db.close()


@callback(
    Output(f'{dashboard}-sim-interval', 'interval'),
    Input(f'{dashboard}-sim-dropdown', 'value'),
)
def visualize_power_gen(sim_speed):
    return sim_speed * 1000



@callback(
    Output(f'{dashboard}-scatter', 'figure'),
    Input(f'{dashboard}-sim-interval', 'n_intervals'),
    State(f'{dashboard}-scatter', 'figure'),
)
def get_power_prediction(n_interval, figure):
    
    # Load ALL Training Data
    if n_interval == 0 or figure is None:
        seed_database()
        df_train = load_data()
        
        fig = go.Figure()

        # TRACE 1: Training History (Blue Line)
        fig.add_trace(go.Scatter(
            x=df_train.index.tolist(), 
            y=df_train["DC POWER"].tolist(),
            mode='lines',
            name='Training Data',
            line=dict(color='blue')
        ))

        # TRACE 2: New Actual Data (Green Dots) - Starts Empty
        fig.add_trace(go.Scatter(
            x=[], 
            y=[],
            mode='lines+markers',
            name='Actual (Test Data)',
            line=dict(color='green', dash='dot')
        ))

        # TRACE 3: API Predictions (Red X) - Starts Empty
        fig.add_trace(go.Scatter(
            x=[], 
            y=[],
            mode='markers',
            name='Prediction (API)',
            marker=dict(color='red', size=8, symbol='x')
        ))

        fig.update_layout(title="Power prediction in 30 days:" ,xaxis_title="Time Index", yaxis_title="DC Power")
        return fig

    # UPDATE: Add One New Point from Test CSV
    else:
        # Safe Data Extraction from Previous Figure
        try:
            # We need to find the last X value to know where to place the next point.
            # Check Trace 1 (New Actuals) first. If empty, check Trace 0 (Training).
            
            trace_new_x = figure["data"][1].get("x", [])
            
            if len(trace_new_x) > 0:
                # We have already added some new points
                last_x = trace_new_x[-1]
            else:
                # No new points yet, get the last point from Training Data (Trace 0)
                trace_train_x = figure["data"][0].get("x", [])
                last_x = trace_train_x[-1]
                
            # Ensure last_x is an integer/float (sometimes plotly returns strings)
            current_time_index = int(last_x)
            next_time_index = current_time_index + 1

        except Exception as e:
            print(f"Error parsing figure data: {e}")
            return no_update

        # Load Test Data
        # We use n_interval to determine which row of the TEST CSV to read.
        # n=1 -> index 0, n=2 -> index 1, etc.
        test_csv_index = n_interval - 1
        
        csv_path = os.path.join(script_dir, "data", "test_data.csv")

        df_test = pd.read_csv(csv_path)
        
        if test_csv_index >= len(df_test):
            print("End of test data reached.")
            return no_update

        next_sample = df_test.iloc[test_csv_index]

        # Call API
        payload = {
            "TIME_DIFF": next_sample["TIME_DIFF"],
            "AMBIENT_TEMPERATURE": next_sample["AMBIENT_TEMPERATURE"],
            "MODULE_TEMPERATURE": float(next_sample["MODULE_TEMPERATURE"]),
            "IRRADIATION": float(next_sample["IRRADIATION"]),
        }

        prediction_value = 0
        try:
            response = requests.post(f"{API_URL}/predict_power_generation", json=payload, timeout=2.0)
            response.raise_for_status()
            prediction_value = response.json().get("DC_POWER", 0)
        except Exception as e:
            print(f"Prediction API error: {e}")
            # continue even if API fails, just to show the Green Actual line
            prediction_value = None

        # Update Figure Traces
        # We reconstruct the figure using go.Figure(figure) to keep current layout
        fig = go.Figure(figure)

        # Extend Trace 1 (Green - Actual)
        # Note: We must extend the existing list
        current_x_1 = list(fig.data[1].x)
        current_y_1 = list(fig.data[1].y)
        
        current_x_1.append(next_time_index)
        current_y_1.append(next_sample["DC_POWER"])

        fig.data[1].x = current_x_1
        fig.data[1].y = current_y_1

        # Extend Trace 2 (Red - Prediction)
        if prediction_value is not None:
            current_x_2 = list(fig.data[2].x)
            current_y_2 = list(fig.data[2].y)
            
            current_x_2.append(next_time_index)
            current_y_2.append(prediction_value)

            fig.data[2].x = current_x_2
            fig.data[2].y = current_y_2

        return fig
