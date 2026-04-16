from fastapi import FastAPI, HTTPException, status
import pyjokes
from pydantic import BaseModel
import wikipedia 

app = FastAPI()

