# models.py with adjustments for establishment-based relationships

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Establishment(Base):
    __tablename__ = 'establishments'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    employees = relationship("Employee", back_populates="establishment")

class Employee(Base):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    establishment_id = Column(Integer, ForeignKey('establishments.id'))
    establishment = relationship("Establishment", back_populates="employees")