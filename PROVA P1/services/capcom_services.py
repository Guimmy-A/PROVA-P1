from repositories.capcom_repository import *

def format_capcom(capcom):
    capcom["_id"] = str(capcom["_id"])
    return capcom

def create_capcom_service(capcom):
    result = create_capcom(capcom.model_dump())
    return {"message": "Capcom criado", "id": str(result.inserted_id)}

def get_all_capcom_service():
    capcoms = get_all_capcom()
    return [format_capcom(capcom) for capcom in capcoms]

def get_capcom_by_id_service(capcom_id):
    try:
        capcom = get_capcom_by_id(capcom_id)
    except:
        return {"error": "ID inválido"}
    if not capcom:
        return {"error": "Capcom não encontrado"}
    return format_capcom(capcom)

def update_capcom_service(capcom_id, capcom):
    try:
        result = update_capcom(capcom_id, capcom.model_dump())
    except:
        return {"error": "ID inválido"}
    if result.matched_count == 0:
        return {"error": "Capcom não encontrado"}
    return {"message": "Capcom atualizado"}

def delete_capcom_service(capcom_id):
    try:
        result = delete_capcom(capcom_id)
    except:
        return {"error": "ID inválido"}
    if result.deleted_count == 0:
        return {"error": "Capcom não encontrado"}
    return {"message": "Capcom removido"}