from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy import text
from .database import engine
from .routes import usuarios, alumnos, reportes
from fastapi.middleware.cors import CORSMiddleware

# Inicializamos la app
app = FastAPI(title="API de Reconocimiento Facial")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ⚠️ en producción limita a ["http://localhost:xxxxx", "http://192.168.1.5:xxxxx"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==== Evento al iniciar la app ====
@app.on_event("startup")
async def startup_db_check():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            print("✅ Conexión a la base de datos exitosa")
    except Exception as e:
        print(f"❌ Error al conectar con la base de datos: {e}")


# ==== Rutas de salud (healthcheck) ====
@app.get("/", tags=["Healthcheck"])
def root():
    return {"message": "✅ API de Reconocimiento Facial en ejecución"}


@app.get("/check_db", tags=["Healthcheck"])
def check_db():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            return JSONResponse(
                status_code=200,
                content={"status": "success", "message": "Conexión a la base de datos exitosa"}
            )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al conectar con la base de datos: {str(e)}"
        )


# ==== Incluimos los Routers ====
app.include_router(usuarios.router, prefix="/usuarios", tags=["Usuarios"])
app.include_router(alumnos.router, prefix="/alumnos", tags=["Alumnos"])
app.include_router(reportes.router, prefix="/reportes", tags=["Reportes"])


# ==== Manejo de errores global ====
@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": "error",
            "code": exc.status_code,
            "message": exc.detail
        }
    )

