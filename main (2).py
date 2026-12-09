from database import Base, engine
from fastapi import FastAPI
from model.course import Course
from model.student import Student

# Creates all database tables defined in your models if they don't exist yet
Base.metadata.create_all(bind=engine)

# Initializes the FastAPI application with a custom title for the API docs
app = FastAPI(title="Students management")
