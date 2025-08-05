from fastapi import FastAPI
from app.api.endpoints import kuesioner
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Sistem Rekomendasi Gaya Belajar Mahasiswa",
    description="Aplikasi untuk memprediksi gaya belajar berdasarkan model VAK.",
    version="1.0"
)

# Menambahkan router
app.include_router(kuesioner.router)

# Mount static untuk CSS dan JS
app.mount("/static", StaticFiles(directory="app/static"), name="static")