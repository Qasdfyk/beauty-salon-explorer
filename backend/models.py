from sqlalchemy import Column, Integer, String, Float
from database import Base

class Salon(Base):
    __tablename__ = "salons"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    address = Column(String)
    district = Column(String)
    phone = Column(String)
    website = Column(String)
    services = Column(String)
    price_range = Column(String)
    rating = Column(Float)
