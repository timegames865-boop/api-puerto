from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models
from database import motor, sesionLocal
from sesion1 import barco, contenedor

models.Base.metadata.create_all(bind=motor)

app = FastAPI(title="API pero ahora con Barcos", description="LA API DE ANTES PERO AHORA TENEMOS BARCOS TAMBIÉN", version="1.0.0")

def get_db():
    db = sesionLocal()
    try:
        yield db
    finally:
        db.close()
    
@app.post("/api/v1/barcos")
def registrar_barco(nuevo_barco: barco, db: Session = Depends(get_db)):
    registro_barco = models.BarcoDB(nombre = nuevo_barco.nombre, capacidad_maxima = nuevo_barco.capacidad_maxima)
    db.add(registro_barco)
    db.commit()
    db.refresh(registro_barco)

    return{
        "Estado": "Exitoso",
        "Mensaje": f"El barco {nuevo_barco.nombre} se ha registrado correctamente."
    }

@app.post("/api/v1/contenedores")
def registrar_contenedor(nuevo_contenedor: contenedor, db: Session = Depends(get_db)):
    registro_contenedor = models.ContenedorDB(contenedor_id = nuevo_contenedor.contenedor_id,
                                              destino = nuevo_contenedor.destino,
                                              peso_kg = nuevo_contenedor.peso_kg,
                                              es_refrigerado =nuevo_contenedor.es_refrigerado,
                                              barco_id = nuevo_contenedor.barco_id)
    
    db.add(registro_contenedor)
    db.commit()
    db.refresh(registro_contenedor)

    return {
        "Estado": "Exitoso",
        "Mensaje": f"El contenedor {registro_contenedor.contenedor_id} fue registrado correctamente"
    }

@app.get("/api/v1/barcos/{id_barco}")
def encontrar_barco(id_barco: int, db: Session = Depends(get_db)):
    
    barco_encontrado = db.query(models.BarcoDB).filter(models.BarcoDB.id == id_barco).first()

    if barco_encontrado is None:
        return{
            "Estado": "Error",
            "Mensaje": f"El barco {id_barco} no existe"
        }
    return {
        "Estado": "Exitoso",
        "Barco": barco_encontrado.nombre,
        "Capacidad_Máxima": barco_encontrado.capacidad_maxima,
        "Contenedores": barco_encontrado.contenedores
    }