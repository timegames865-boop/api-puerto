from sqlalchemy import String, Integer, Column, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class BarcoDB(Base):
    __tablename__ = "Barcos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    capacidad_maxima = Column(Integer)

    contenedores = relationship("ContenedorDB", back_populates="barco")


class ContenedorDB(Base):
    __tablename__ = "Contenedores"

    id = Column(Integer, primary_key=True, index=True)

    contenedor_id = Column(String, unique=True, index=True)
    destino = Column(String)
    peso_kg = Column(Float) 
    es_refrigerado = Column(Boolean)

    barco_id = Column(Integer, ForeignKey("Barcos.id"))

    barco = relationship("BarcoDB", back_populates="contenedores")