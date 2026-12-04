# utils/dependencies.py
# Verification et extraction de l'utilisateur connecte via JWT

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from utils.auth_utils import verify_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# -----------------------------------------------
# Recuperer l'utilisateur connecte depuis le token
# -----------------------------------------------
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = verify_token(token)
        return {
            "id": payload.get("id"),
            "nom": payload.get("nom"),
            "role": payload.get("role")
        }
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Token invalide ou expiré"
        )

# -----------------------------------------------
# Verifier que l'utilisateur est Admin
# -----------------------------------------------
def require_admin(current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Accès réservé à l'administrateur"
        )
    return current_user

# -----------------------------------------------
# Verifier que l'utilisateur est Enseignant
# -----------------------------------------------
def require_enseignant(current_user: dict = Depends(get_current_user)):
    if current_user["role"] not in ("enseignant", "assistant"):
        raise HTTPException(
            status_code=403,
            detail="Accès réservé à l'enseignant"
        )
    return current_user

# -----------------------------------------------
# Verifier que l'utilisateur est Parent
# -----------------------------------------------
def require_parent(current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "parent":
        raise HTTPException(
            status_code=403,
            detail="Accès réservé au parent"
        )
    return current_user