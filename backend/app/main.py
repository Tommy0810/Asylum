"""ASYLUM DIGITAL - applicazione FastAPI.

Avvio (dalla cartella backend):  uvicorn app.main:app --reload
Il server espone le API REST (/api/...) e le pagine del sito (cartella frontend).
Documentazione delle API: http://localhost:8000/docs
"""
import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.config import FRONTEND_DIR
from app.routers import admin, auth, bookings, catalog, feedback

app = FastAPI(
    title="ASYLUM DIGITAL API",
    description="API del prototipo per l'ASylum - Museo delle Arti Marinare di Milazzo "
                "(Project Work, Universita' Telematica Pegaso).",
    version="1.0",
)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, error: Exception):
    """Errore imprevisto: il dettaglio tecnico va nel terminale del server,
    al browser arriva un messaggio in JSON che la pagina sa mostrare."""
    logging.getLogger("asylum").exception("Errore imprevisto su %s", request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Errore interno del server: controlla il terminale"})


app.include_router(auth.router)
app.include_router(catalog.router)
app.include_router(bookings.router)
app.include_router(feedback.router)
app.include_router(admin.router)

# Le pagine HTML, CSS, JavaScript e le immagini sono servite dallo stesso server
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
