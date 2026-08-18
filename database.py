from pymongo import MongoClient
from pymongo.server_api import ServerApi
import certifi

MONGO_URI = "mongodb+srv://sseethalakshmi695_db_user:seetha695@cluster0.wjdizcq.mongodb.net/?appName=Cluster0"

client = MongoClient(
    MONGO_URI,
    server_api=ServerApi("1"),
    tls=True,
    tlsCAFile=certifi.where(),
    connectTimeoutMS=30000,
    serverSelectionTimeoutMS=30000
)

db = client["Data_Redundancy_System"]
collection = db["records"]

print("MongoDB client created successfully!")