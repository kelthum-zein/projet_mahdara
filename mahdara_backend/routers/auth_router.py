from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database import get_connection
from utils.auth_utils import verify_password, create_token

router = APIRouter()


class LoginData(BaseModel):
    email: str
    password: str


@router.post("/auth/login")
def login(data: LoginData):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id_utilisateur, nom, role, mot_de_passe FROM utilisateurs WHERE email = :email",
        {"email": data.email}
    )
    user = cursor.fetchone()

    if not user:
        raise HTTPException(status_code=401, detail="Email incorrect")

    if not verify_password(data.password, user[3]):
        raise HTTPException(status_code=401, detail="Mot de passe incorrect")

    token = create_token({
        "id": user[0],
        "nom": user[1],
        "role": user[2]
    })

    return {
        "token": token,
        "role": user[2],
        "nom": user[1],
        "id": user[0]
    }