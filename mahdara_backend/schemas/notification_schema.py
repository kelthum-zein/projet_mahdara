from pydantic import BaseModel
from typing import Optional

# عند إرسال إشعار جديد
class NotificationCreate(BaseModel):
    id_destinataire: int
    titre: str
    message: str
    type_notification: Optional[str] = "info"

# عند إرجاع بيانات إشعار
class NotificationResponse(BaseModel):
    id_notification: int
    id_destinataire: int
    titre: str
    message: str
    type_notification: str
    lu: bool
    date_envoi: str