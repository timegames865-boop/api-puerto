from pydantic import BaseModel, Field, field_validator
from typing import Optional

class barco(BaseModel):
    nombre: str
    capacidad_maxima: int

class contenedor(BaseModel):
    contenedor_id: str = Field(..., min_length=5)
    destino: str = Field(..., min_length=3, max_length=50)
    peso_kg: float = Field(..., gt=0, description="El peso debe ser estrictamente mayor a 0")
    es_refrigerado: bool = False

    barco_id: Optional[int] = None

    @field_validator("contenedor_id")
    @classmethod 
    def validar_formato_id(cls, valor_id):
        if not valor_id.startswith("C-"):
            raise ValueError("El ID debe empezar con C-")
        return valor_id.upper()
    
    model_config = {
        "json_schema_extra":{
            "examples": [
                {
                    "contenedor_id": "C-12345",
                    "destino": "Puerto del Callao",
                    "peso_kg": 2500.5,
                    "es_refrigerado": True
                }
            ]
        }
    }

if __name__ == "__main__":
    print("Prueba 1 de Contenedores")
    mi_contenedor = contenedor(contenedor_id="C-125", destino="Puerto del Callao", peso_kg = 1000)
    print(mi_contenedor.model_dump_json(indent=2))