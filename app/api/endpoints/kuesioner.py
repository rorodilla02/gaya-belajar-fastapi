from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.model_loader import load_model_and_encoder
from app.services.processor import prediksi_label, proses_jawaban
from app.core.data import soal_list
from app.recommendations.recommendation import description_dict, recommendation_dict, icon_dict

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

# Load model dan encoder
model, encoder = load_model_and_encoder()

@router.get("/", response_class=HTMLResponse)
def tampil_home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@router.get("/detail", response_class=HTMLResponse)
def tampil_detail(request: Request):
    return templates.TemplateResponse("detail.html", {"request": request})

@router.get("/kuesioner", response_class=HTMLResponse)
def tampil_kuesioner(request: Request):
    return templates.TemplateResponse("kuesioner.html", {
        "request": request,
        "soal_list": soal_list
    })

@router.post("/kuesioner", response_class=HTMLResponse)
async def proses_jawaban_post(
    request: Request,
    Q1: str = Form(...), Q2: str = Form(...), Q3: str = Form(...),
    Q4: str = Form(...), Q5: str = Form(...), Q6: str = Form(...),
    Q7: str = Form(...), Q8: str = Form(...), Q9: str = Form(...),
    Q10: str = Form(...)
):
    jawaban_list = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10]

    # Panggil fungsi proses_jawaban dari processor.py
    visual_scaled, auditory_scaled, kinesthetic_scaled = proses_jawaban(jawaban_list)
    
    # Panggil prediksi_label yang sekarang hanya mengembalikan label
    label = prediksi_label(model, encoder, visual_scaled, auditory_scaled, kinesthetic_scaled)

    description = description_dict.get(label, "Deskripsi belum tersedia.")
    tips_belajar = recommendation_dict.get(label, [])
    icon_filename = icon_dict.get(label, "default.png")

    return templates.TemplateResponse("result.html", {
        "request": request,
        "gaya": label,
        "deskripsi": description,
        "recommendation": tips_belajar,
        "icon": icon_filename,
        "visual": visual_scaled,
        "auditory": auditory_scaled,
        "kinesthetic": kinesthetic_scaled
    })

@router.get("/result", response_class=HTMLResponse)
async def tampil_hasil_dari_url_dibagikan(request: Request, gaya: str = None):
    if gaya is None:
        return templates.TemplateResponse("home.html", {"request": request})

    gaya_terpilih = gaya.replace("_", " ")
    gaya_terpilih = gaya_terpilih.title()

    if gaya_terpilih == "Auditory":
        gaya_terpilih = "Auditori"
    elif gaya_terpilih == "Kinesthetic":
        gaya_terpilih = "Kinestetik"
    if " " in gaya_terpilih:
        gaya_terpilih = gaya_terpilih.replace(" ", "-")

    description = description_dict.get(gaya_terpilih, "Deskripsi belum tersedia.")
    tips_belajar = recommendation_dict.get(gaya_terpilih, [])
    icon_filename = icon_dict.get(gaya_terpilih, "default.png")

    return templates.TemplateResponse("result.html", {
        "request": request,
        "gaya": gaya_terpilih,
        "deskripsi": description,
        "recommendation": tips_belajar,
        "icon": icon_filename,
        "visual": 0,
        "auditory": 0,
        "kinesthetic": 0
    })