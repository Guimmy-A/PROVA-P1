from database import capcom_collection
from bson import ObjectId

def create_capcom(capcom_dict):
    return capcom_collection.insert_one(capcom_dict)

def get_all_capcom():
    return list(capcom_collection.find())

def get_capcom_by_id(capcom_id):
    return capcom_collection.find_one({"_id": ObjectId(capcom_id)})

def update_capcom(capcom_id, capcom_dict):
    return capcom_collection.update_one(
        {"_id": ObjectId(capcom_id)},
        {"$set": capcom_dict}
    )

def delete_capcom(capcom_id):
    return capcom_collection.delete_one(
        {"_id": ObjectId(capcom_id)}
    )