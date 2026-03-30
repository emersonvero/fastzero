from fastapi import FastAPI

app = FastAPI()


@app.get("/Santa")
def read_root():
    return {"message": "SANTA CRUZ FUTEBOL CLUBE eh cobra"}
