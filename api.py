from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/hello")
async def get_hello(request: Request):
    message = f"Hello from Svyrydov Ihor KP-31"
    protocol = request.url.scheme

    return {
        "message": message,
        "protocol": protocol
    }