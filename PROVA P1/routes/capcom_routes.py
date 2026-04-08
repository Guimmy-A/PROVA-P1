from fastapi import APIRouter
from schemas.capcom_schemas import Capcom
from bson import ObjectId
from services.capcom_services import create_capcom_service, delete_capcom_service, update_capcom_service, get_all_capcom_service, get_capcom_by_id_service

router = APIRouter()

@router.get("/capcom")
def list_capcom():
    return get_all_capcom_service()

@router.post("/capcom")
def create_capcom(capcom: Capcom):
    return create_capcom_service(capcom)

@router.get("/capcom/{capcom_id}")
def get_capcom(capcom_id: str):
    return get_capcom_by_id_service(capcom_id)

@router.delete("/capcom/{capcom_id}")
def delete_item(capcom_id: str):
    return delete_capcom_service(capcom_id)

@router.put("/capcom/{capcom_id}")
def update_capcom(capcom_id: str, capcom_data: Capcom):
    return update_capcom_service(capcom_id, capcom_data)