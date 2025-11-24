from sqlalchemy import Column, Integer, Float, DateTime
from solar_plant.power_prediction.data.database import Base

# This class inherits from 'Base', making it a Database Table
class SolarData(Base):
    # The name of the table inside PostgreSQL
    __tablename__ = "solar_data"

    # Define columns (Make sure these match your CSV columns!)
    ID = Column(Integer, primary_key=True, index=True)
    TIME_DIFF = Column(Integer) 
    AMBIENT_TEMPERATURE = Column(Float)  
    MODULE_TEMPERATURE = Column(Float)  
    IRRADIATION = Column(Float)   
    DC_POWER = Column(Float)