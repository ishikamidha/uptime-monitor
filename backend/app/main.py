from fastapi import FastAPI
app = FastAPI()
@app.get("/health")
def get_health():
    return{"status" : "ok"}

@app.get("/echo/{word}")
def get_echo(word:str):
    return{"word" : word, "length" : len(word)}
