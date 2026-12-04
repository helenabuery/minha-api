from fastapi import FastAPI
import os, socket


app = FastAPI()


@app.get("/")
def raiz():
     return {"mensagem": "Olá do Docker!", "container": socket.gethostname(),
     "ambiente": os.getenv("APP_ENV", "desenvolvimento")}