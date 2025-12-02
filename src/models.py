from pathlib import Path

from sqlalchemy import (
    Column, 
    Integer, 
    String, 
    create_engine, 
    ForeignKey, 
    Table
)


from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# OCNFIGURACION DE LA BASE DE DATOS
# =============================
#Directoriio base del proyecto (carpeta src y data)
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "estudiantes.db"

engine = create_engine(f"sqlite:///{DB_PATH}", echo=True)

#clase base para los modelos (metadatos deñl ORM)

Base = declarative_base()

#Fabrica de sesiones
SessionLocal = sessionmaker(bind=engine)

# CREACION DE TABLAS
# =============================

class Estudiante(Base): #equivalnete a la tabla Estuidiante
    __tablename__ = "estudiantes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    carrera = Column(String, nullable=False)

    def __repr__(self):
        return f"<Estudiante(id={self.id}, nombre={self.nombre}, carrera={self.carrera})>"
    
def crear_tablas() -> None:
    """Crea en la base de datos las tablas definidas 
    en los modelos ORM (si no existen)."""
    Base.metadata.create_all(bind=engine)
