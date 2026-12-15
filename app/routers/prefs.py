"""用户偏好接口（草案）。"""
import json

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import UserPref

router = APIRouter(tags=["prefs"])

CURRENT_USER = "demo-user"  # 占位：接入 SSO 前没有真实用户体系


class PrefsIn(BaseModel):
    """偏好更新入参。"""

    locale: str | None = None
    default_view: str | None = None
    page_size: int | None = None


@router.get("/prefs/me")
def get_my_prefs(db: Session = Depends(get_db)) -> dict:
    """读取当前用户偏好。"""
    row = db.get(UserPref, CURRENT_USER)
    return json.loads(row.prefs) if row else {}


@router.put("/prefs/me")
def update_my_prefs(payload: PrefsIn, db: Session = Depends(get_db)) -> dict:
    """更新当前用户偏好。"""
    row = db.get(UserPref, CURRENT_USER)
    if row is None:
        row = UserPref(user_key=CURRENT_USER, prefs="{}")
        db.add(row)
    prefs = json.loads(row.prefs)
    prefs.update({k: v for k, v in payload.model_dump(exclude_unset=True).items() if v is not None})
    row.prefs = json.dumps(prefs, ensure_ascii=False)
    db.commit()
    return prefs
