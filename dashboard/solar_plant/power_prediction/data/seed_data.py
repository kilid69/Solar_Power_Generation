import pandas as pd
from solar_plant.power_prediction.data.database import engine, Base
from solar_plant.power_prediction.data.models import SolarData
from pathlib import Path

def seed_database():
    print("--- Starting Database Seeding ---")
    
    # 1. Read CSV
    csv_path = "train_data.csv" 
    try:
        df = pd.read_csv(f"{Path(__file__).parent.resolve()}/{csv_path}")
        print(f"Loaded CSV with {len(df)} rows.")
    except FileNotFoundError:
        print("Error: CSV file not found. Please check the name.")
        return

    # 2. Create the tables in the database
    Base.metadata.create_all(bind=engine)
    print("Database tables created.")

    # 3. Write data to Postgres
    try:
        df.to_sql(
            name='solar_data',
            con=engine, 
            if_exists='replace',
            index=False 
        )
        print("Data successfully uploaded to PostgreSQL!")
    except Exception as e:
        print(f"Error uploading data: {e}")


    