from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func
from database.db import Base


class RainfallData(Base):
    """Stores historical rainfall data for each city"""
    __tablename__ = "rainfall_data"

    id          = Column(Integer, primary_key=True, index=True)
    city        = Column(String, nullable=False)
    latitude    = Column(Float, nullable=False)
    longitude   = Column(Float, nullable=False)
    year        = Column(Integer, nullable=False)
    month       = Column(Integer, nullable=False)  # 1-12
    rainfall_mm = Column(Float, nullable=False)
    created_at  = Column(DateTime, default=func.now())

    def to_dict(self):
        return {
            "city":         self.city,
            "latitude":     self.latitude,
            "longitude":    self.longitude,
            "year":         self.year,
            "month":        self.month,
            "rainfall_mm":  self.rainfall_mm
        }


class CalculationHistory(Base):
    """Stores every calculation a user runs"""
    __tablename__ = "calculation_history"

    id                      = Column(Integer, primary_key=True, index=True)
    city                    = Column(String, nullable=False)
    roof_area_m2            = Column(Float, nullable=False)
    members                 = Column(Integer, nullable=False)
    annual_collection_litres = Column(Float, nullable=False)
    tank_size_litres        = Column(Integer, nullable=False)
    annual_savings_inr      = Column(Float, nullable=False)
    payback_years           = Column(Float, nullable=True)
    created_at              = Column(DateTime, default=func.now())

    def to_dict(self):
        return {
            "city":                      self.city,
            "roof_area_m2":              self.roof_area_m2,
            "members":                   self.members,
            "annual_collection_litres":  self.annual_collection_litres,
            "tank_size_litres":          self.tank_size_litres,
            "annual_savings_inr":        self.annual_savings_inr,
            "payback_years":             self.payback_years,
            "created_at":                str(self.created_at)
        }