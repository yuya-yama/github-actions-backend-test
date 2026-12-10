from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
def hello() -> dict[str, str]:
    print("Hello API was called", flush=True)
    return {"message": "Hello, GitHub Actions!"}
