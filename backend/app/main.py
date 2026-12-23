from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(title="ProSawaari API", 
description="Backend API for ProSawaari ride-hailing application", 
version="1.0.0")

# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to ProSawaari Commutes", 
    "status": "Application is running."
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", 
    "application": "ProSawaari"
     }

# About endpoint
@app.get("/about")
def about():
    return {"application": "ProSawaari", 
    "description": "Ride-hailing application", 
    "backend": "Python FastAPI"
    }
