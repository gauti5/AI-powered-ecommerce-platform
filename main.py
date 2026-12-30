
from fastapi import FastAPI
from backend.routes import cart, chatbot, orders, products
import os
import logfire
import uvicorn

# Intialize FastAPI App
app=FastAPI()

# configuration of Logfire
logfire.configure(send_to_logfire='if-token-present')
logfire.instrument_fastapi(app)
logfire.instrument_pydantic()

# Create a upload folders 
UPLOAD_FOLDER="uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
    
    
# Include API Route modules
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(chatbot.router)
app.include_router(orders.router)

# Serve uploaded files statistically
from fastapi.staticfiles import StaticFiles 
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Serve Frontend
app.mount("/", StaticFiles(directory="Frontend", html=True), name="frontend")

if __name__=='__main__':
    print("Starting backend server(fastapi)..")
    uvicorn.run(app, host="0.0.0.0", port=8000)
    