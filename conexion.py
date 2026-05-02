from pymongo import MongoClient

def get_db():
    client = MongoClient("mongodb+srv://21030017:Gagxp31MYTSCA6EP@clusterbd-21030017.qgtqqvn.mongodb.net/")
    return client["PracticaAWS"]