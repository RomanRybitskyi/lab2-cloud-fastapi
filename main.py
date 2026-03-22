from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
    <html>
        <head><title>Lab 2 - Cloud Deploy</title></head>
        <body style="font-family: sans-serif; text-align: center; margin-top: 100px;">
            <h1>✅ Веб-сервіс успішно розгорнуто в хмарі!</h1>
            <p>Модель обслуговування: <b>PaaS (Platform as a Service)</b></p>
            <p>Бекенд: <b>FastAPI</b></p>
        </body>
    </html>
    """
