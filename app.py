from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Configuración de la cadena de conexión a SQL Server
SERVER = r'GARY\SQLEXPRESS' 
DATABASE = 'PythonTestDB' # La base de datos que creamos en SSMS
DRIVER = 'ODBC Driver 17 for SQL Server' 

CONN_STR = f"mssql+pyodbc://@{SERVER}/{DATABASE}?driver={DRIVER}&trusted_connection=yes"

# 2. Creación del motor de conexión
engine = create_engine(CONN_STR)

# 3. Definición de la arquitectura del ORM
Base = declarative_base()

class Usuario(Base):
    __tablename__ = 'usuarios_test'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(50), nullable=False)
    correo = Column(String(50), unique=True)

# 4. Creación de la tabla en SQL Server (si no existe) y apertura de la sesión
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

try:
    # 5. Prueba de inserción (CRUD)
    nuevo_usuario = Usuario(nombre="Estudiante Python", correo="contacto@test.com")
    session.add(nuevo_usuario)
    session.commit()
    print("\n[ÉXITO] ¡Conexión establecida! Se creó la tabla y se guardó el usuario en SQL Server.")

    # 6. Prueba de lectura
    print("\n--- Usuarios Registrados en la BD ---")
    usuarios = session.query(Usuario).all()
    for u in usuarios:
        print(f"ID: {u.id} | Nombre: {u.nombre} | Correo: {u.correo}")
        
except Exception as e:
    print(f"\n[ERROR] Ocurrió un problema al conectar con SQL Server:\n{e}")
finally:
    session.close()