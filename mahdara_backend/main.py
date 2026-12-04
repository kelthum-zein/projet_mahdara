from fastapi import FastAPI
from database import get_connection
from routers import admin_router, auth_router, parent_router, teacher_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(admin_router.router)
app.include_router(teacher_router.router)
app.include_router(parent_router.router)


@app.get("/test")
def test_db():
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT 1 FROM DUAL")
        cursor.fetchone()
        connection.close()
        return {"status": "Connexion Oracle reussie"}
    except Exception as e:
        return {"status": "Erreur", "detail": str(e)}