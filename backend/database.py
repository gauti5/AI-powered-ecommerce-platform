# Database configuration and MongoDB connection setup

from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.getcwd(), ".env"))

# Get MongoDB connection string from enviornment
MONGO_URI=os.getenv("MONGO_URI")

# Initialize MongoDB Client and Database
client=MongoClient(MONGO_URI)
db=client["ecommerce_db"]

# collections
users_collection=db["users"]
products_collection=db["collections"]
orders_collection=db["orders"]
cart_collection=db["cart"]