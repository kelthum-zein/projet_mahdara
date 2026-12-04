from pydantic import BaseModel
from typing import Optional

# عند إضافة تقدم جديد
class ProgressionCreate(BaseModel):
    id_eleve: int
    date_progression: str
    type_progression: str  # nouveau ou revision
    id_hizb_debut: int
    thum_debut: int
    id_hizb_fin: int
    thum_fin: int
    commentaire: Optional[str] = None

# عند تعديل تقدم
class ProgressionUpdate(BaseModel):
    type_progression: Optional[str] = None
    id_hizb_fin: Optional[int] = None
    thum_fin: Optional[int] = None
    commentaire: Optional[str] = None

# عند إرجاع بيانات تقدم
class ProgressionResponse(BaseModel):
    id_progression: int
    id_eleve: int
    date_progression: str
    type_progression: str
    id_hizb_debut: int
    thum_debut: int
    id_hizb_fin: int
    thum_fin: int
    commentaire: Optional[str] = None