import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGODB_URI")
db_name = os.getenv("MONGODB_DB")
collection_name = os.getenv("MONGODB_COLLECTION")

client = MongoClient(uri)
db = client[db_name]
collection = db[collection_name]

def save_conversation(user_input: str, answer: str, feedback: str = None):
    doc = {
        "user_input": user_input,
        "answer": answer,
        "feedback": feedback
    }
    collection.insert_one(doc)

def update_feedback(doc_id, feedback: str):
    collection.update_one({"_id": doc_id}, {"$set": {"feedback": feedback}})
