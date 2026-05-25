from fastapi import FastAPI
from fastapi import UploadFile
from fastapi import File
from fastapi import Form

from fastapi.staticfiles import StaticFiles

from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse

from datetime import datetime

from app.database import engine
from app.database import SessionLocal

from app.models import Base
from app.models import Kegiatan

import os
import json
import shutil

app = FastAPI()

Base.metadata.create_all(bind=engine)

# =====================================
# STATIC
# =====================================

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

UPLOAD_FOLDER = "app/static/uploads"

SETTINGS_FILE = "app/data/settings.json"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    "app/data",
    exist_ok=True
)

# =====================================
# SETTINGS
# =====================================

if not os.path.exists(SETTINGS_FILE):

    with open(SETTINGS_FILE, "w") as file:

        json.dump({

            "running_text":
            "Selamat datang di Fakultas Ushuluddin, Adab dan Dakwah"

        }, file)


def load_settings():

    with open(SETTINGS_FILE, "r") as file:

        return json.load(file)


def save_settings(settings):

    with open(SETTINGS_FILE, "w") as file:

        json.dump(settings, file, indent=4)


# =====================================
# LOAD DATA
# =====================================

def load_data():

    db = SessionLocal()

    kegiatan = db.query(Kegiatan).all()
    print(kegiatan)

    hasil = []

    for item in kegiatan:

        hasil.append({

            "id": item.id,

            "judul": item.judul,

            "tanggal": item.tanggal,

            "hari": item.hari,

            "waktu": item.waktu,

            "tempat": item.tempat,

            "banner": item.banner
        })

    db.close()

    return hasil


# =====================================
# FORMAT TANGGAL
# =====================================

def format_tanggal_indo(tanggal):

    bulan_indo = {

        "01": "Januari",
        "02": "Februari",
        "03": "Maret",
        "04": "April",
        "05": "Mei",
        "06": "Juni",
        "07": "Juli",
        "08": "Agustus",
        "09": "September",
        "10": "Oktober",
        "11": "November",
        "12": "Desember"
    }

    tahun = tanggal[0:4]

    bulan = tanggal[5:7]

    hari = tanggal[8:10]

    return (
        f"{hari} "
        f"{bulan_indo[bulan]} "
        f"{tahun}"
    )


# =====================================
# TV DISPLAY
# =====================================

@app.get("/", response_class=HTMLResponse)
def tv_display():

    data = load_data()

    settings = load_settings()

    slides = ""

    for item in data:

        tanggal_indo = format_tanggal_indo(
            item["tanggal"]
        )

        slides += f"""

        <div class="slide fade">

            <img
                src="/static/uploads/{item["banner"]}"
                class="banner"
            >

            <div class="overlay">

                <div class="left-section">

                    <div class="badge">

                        📅 KEGIATAN

                    </div>

                    <div class="title">

                        {item["judul"]}

                    </div>

                    <div class="event-info">

                        <div class="event-item">
                            📅 {item["hari"]}, {tanggal_indo}
                        </div>

                        <div class="event-item">
                            🕘 {item["waktu"]}
                        </div>

                        <div class="event-item">
                            📍 {item["tempat"]}
                        </div>

                    </div>

                </div>

                <div class="right-section">

                    <div class="sholat-card">

                        <div class="sholat-title">

                            🕌 JADWAL SHOLAT

                        </div>

                        <div class="sholat-date">

                            Selasa, 20 Mei 2026

                        </div>

                        <div class="sholat-item">

                            <span>🌙 Subuh</span>

                            <div class="jam-pill">
                                04:15
                            </div>

                        </div>

                        <div class="sholat-item">

                            <span>☀️ Dzuhur</span>

                            <div class="jam-pill">
                                11:40
                            </div>

                        </div>

                        <div class="sholat-item">

                            <span>🌤️ Ashar</span>

                            <div class="jam-pill">
                                15:00
                            </div>

                        </div>

                        <div class="sholat-item">

                            <span>🌇 Maghrib</span>

                            <div class="jam-pill orange">
                                17:30
                            </div>

                        </div>

                        <div class="sholat-item">

                            <span>🌙 Isya</span>

                            <div class="jam-pill purple">
                                18:45
                            </div>

                        </div>

                        <div class="ayat">

                            "Sesungguhnya sholat itu adalah
                            fardhu yang ditentukan waktunya
                            atas orang-orang beriman."

                            <br><br>

                            <span>
                                (QS. An-Nisa: 103)
                            </span>

                        </div>

                    </div>

                </div>

            </div>

        </div>

        """

    return f"""

    <!DOCTYPE html>

    <html>

    <head>

        <title>
            FUAD DIGITAL INFORMATION
        </title>

        <meta charset="utf-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1"
        >

        <script src="https://cdn.tailwindcss.com"></script>

        <link
            rel="icon"
            href="/static/favicon.ico"
        >

        <style>

        * {{

            margin:0;
            padding:0;
            box-sizing:border-box;
        }}

        body {{

            overflow:hidden;

            background:#000;

            font-family:
            Arial,
            sans-serif;
        }}

        .slide {{

            position:absolute;

            width:100vw;
            height:100vh;

            display:none;
        }}

        .banner {{

            width:100%;
            height:100%;

            object-fit:cover;

            filter:brightness(.85);

            animation:
            zoom 15s ease-in-out infinite;
        }}

        @keyframes zoom {{

            0% {{
                transform:scale(1);
            }}

            50% {{
                transform:scale(1.08);
            }}

            100% {{
                transform:scale(1);
            }}
        }}

        .overlay {{

            position:absolute;

            inset:0;

            background:
            linear-gradient(
                to right,
                rgba(0,0,0,.75),
                rgba(0,0,0,.15)
            );

            display:flex;

            justify-content:space-between;
        }}

        /* =================================
        TOPBAR
        ================================= */

        .topbar {{

            position:absolute;

            top:0;
            left:0;
            right:0;

            height:130px;

            background:
            linear-gradient(
                90deg,
                #003b95,
                #002766
            );

            display:flex;

            justify-content:space-between;

            align-items:center;

            padding:0 35px;

            z-index:9999;
        }}

        .brand-area {{

            display:flex;

            align-items:center;

            gap:20px;
        }}

        .logo {{

            width:80px;
            height:80px;

            border-radius:50%;

            object-fit:cover;
        }}

        .brand-title {{

            color:white;

            font-size:34px;

            font-weight:800;
        }}

        .brand-sub {{

            color:white;

            font-size:18px;

            opacity:.9;
        }}

        .top-right {{

            display:flex;

            align-items:center;

            gap:50px;

            color:white;
        }}

        .weather-box {{

            display:flex;

            align-items:center;

            gap:18px;
        }}

        .weather-icon {{

            font-size:60px;
        }}

        .weather-info {{

            line-height:1.2;
        }}

        .weather-city {{

            font-size:18px;
        }}

        .weather-temp {{

            font-size:52px;

            font-weight:bold;
        }}

        .weather-status {{

            font-size:18px;
        }}

        .clock-box {{

            text-align:right;
        }}

        .clock {{

            font-size:58px;

            font-weight:bold;
        }}

        .date {{

            font-size:20px;
        }}

        /* =================================
        LEFT
        ================================= */

        .left-section {{

            width:65%;

            padding:

            190px
            50px
            100px
            50px;

            color:white;
        }}

        .badge {{

            display:inline-block;

            background:#0066ff;

            padding:16px 30px;

            border-radius:20px;

            font-size:30px;

            font-weight:bold;

            margin-bottom:35px;
        }}

        .title {{

            font-size:35px;

            font-weight:900;

            line-height:1.05;

            max-width:950px;

            margin-bottom:40px;

            text-shadow:
            0 4px 20px rgba(0,0,0,.4);
        }}

        .event-info {{

            width:700px;

            background:
            rgba(0,0,0,.35);

            border-radius:20px;

            overflow:hidden;

            backdrop-filter:blur(8px);
        }}

        .event-item {{

            padding:22px 30px;

            border-bottom:
            1px solid rgba(255,255,255,.08);

            font-size:34px;

            font-weight:600;
        }}

        /* =================================
        RIGHT
        ================================= */

        .right-section {{

            width:450px;

            padding-top:170px;

            padding-right:40px;
        }}

        .sholat-card {{

            background:
            linear-gradient(
                180deg,
                rgba(0,18,52,.95),
                rgba(0,0,0,.9)
            );

            border-radius:35px;

            padding:35px;

            border:
            2px solid rgba(255,215,0,.4);

            color:white;

            backdrop-filter:blur(10px);

            box-shadow:
            0 10px 40px rgba(0,0,0,.4);
        }}

        .sholat-title {{

            text-align:center;

            font-size:42px;

            font-weight:900;

            margin-bottom:15px;

            color:#fff;
        }}

        .sholat-date {{

            text-align:center;

            font-size:22px;

            margin-bottom:30px;

            color:#facc15;
        }}

        .sholat-item {{

            display:flex;

            justify-content:space-between;

            align-items:center;

            padding:18px 0;

            border-bottom:
            1px solid rgba(255,255,255,.08);

            font-size:34px;
        }}

        .jam-pill {{

            background:#0b3b82;

            min-width:130px;

            text-align:center;

            padding:12px 18px;

            border-radius:20px;

            font-weight:bold;
        }}

        .orange {{
            color:#ff9800;
        }}

        .purple {{
            color:#c084fc;
        }}

        .ayat {{

            margin-top:30px;

            text-align:center;

            font-size:20px;

            line-height:1.6;

            color:#e5e7eb;
        }}

        .ayat span {{
            color:#facc15;
        }}

        /* =================================
        RUNNING TEXT
        ================================= */

        .running-text {{

            position:absolute;

            bottom:0;

            width:100%;

            height:70px;

            background:
            linear-gradient(
                90deg,
                #002766,
                #003b95
            );

            overflow:hidden;

            display:flex;

            align-items:center;

            z-index:9999;
        }}

        .speaker {{

            width:90px;

            height:100%;

            display:flex;

            align-items:center;

            justify-content:center;

            font-size:35px;

            color:white;

            border-right:
            1px solid rgba(255,255,255,.15);
        }}

        .marquee {{

            white-space:nowrap;

            color:white;

            font-size:30px;

            font-weight:600;

            padding-left:100%;

            animation:
            marquee 30s linear infinite;
        }}

        @keyframes marquee {{

            0% {{
                transform:translateX(0);
            }}

            100% {{
                transform:translateX(-100%);
            }}
        }}

        .fade {{
            animation:fadeEffect 1s;
        }}

        @keyframes fadeEffect {{

            from {{
                opacity:.4;
            }}

            to {{
                opacity:1;
            }}
        }}

        </style>

    </head>

    <body>

        <!-- TOPBAR -->

        <div class="topbar">

            <div class="brand-area">

                <img
                    src="/static/logo.png"
                    class="logo"
                >

                <div>

                    <div class="brand-title">

                        FUAD DIGITAL INFORMATION

                    </div>

                    <div class="brand-sub">

                        Fakultas Ushuluddin,
                        Adab dan Dakwah

                    </div>

                </div>

            </div>

            <div class="top-right">

                <div class="weather-box">

                    <div class="weather-icon">
                        ⛅
                    </div>

                    <div class="weather-info">

                        <div class="weather-city">
                            Tulungagung, Jawa Timur
                        </div>

                        <div class="weather-temp">
                            28°C
                        </div>

                        <div class="weather-status">
                            Cerah Berawan
                        </div>

                    </div>

                </div>

                <div class="clock-box">

                    <div
                        id="clock"
                        class="clock"
                    ></div>

                    <div
                        id="date"
                        class="date"
                    ></div>

                </div>

            </div>

        </div>

        <!-- SLIDES -->

        {slides}

        <!-- RUNNING TEXT -->

        <div class="running-text">

            <div class="speaker">
                🔊
            </div>

            <div class="marquee">

                {settings["running_text"]}

            </div>

        </div>

        <script>

        // =================================
        // SLIDER
        // =================================

        let slideIndex = 0

        const slides =
            document.querySelectorAll('.slide')

        function showSlides() {{

            slides.forEach(slide => {{
                slide.style.display = 'none'
            }})

            slideIndex++

            if(slideIndex > slides.length) {{
                slideIndex = 1
            }}

            if(slides.length > 0) {{

                slides[
                    slideIndex - 1
                ].style.display = 'block'
            }}

            setTimeout(showSlides, 7000)
        }}

        showSlides()

        // =================================
        // CLOCK
        // =================================

        function updateClock() {{

            const now = new Date()

            const jam =
            now.toLocaleTimeString(
                'id-ID'
            )

            const tanggal =
            now.toLocaleDateString(
                'id-ID',
                {{

                    weekday:'long',
                    day:'numeric',
                    month:'long',
                    year:'numeric'
                }}
            )

            document.getElementById(
                'clock'
            ).innerHTML = jam

            document.getElementById(
                'date'
            ).innerHTML = tanggal
        }}

        setInterval(updateClock, 1000)

        updateClock()

        // =================================
        // AUTO REFRESH
        // =================================

        setTimeout(() => {{

            location.reload()

        }}, 60000)

        </script>

    </body>

    </html>

    """


# =====================================
# ADMIN PANEL
# =====================================

@app.get("/admin", response_class=HTMLResponse)
def admin():

    data = load_data()

    settings = load_settings()

    rows = ""

    for item in data:

        rows += f"""

        <tr class="border-b border-slate-800">

            <td class="p-4">

                <img
                    src="/static/uploads/{item["banner"]}"
                    class="w-32 h-20 rounded-xl object-cover"
                >

            </td>

            <td class="p-4">
                {item["judul"]}
            </td>

            <td class="p-4">
                {item["tanggal"]}
            </td>

            <td class="p-4">
                {item["hari"]}
            </td>

            <td class="p-4">
                {item["waktu"]}
            </td>

            <td class="p-4">
                {item["tempat"]}
            </td>

            <td class="p-4">

                <a
                    href="/hapus/{item["id"]}"
                    class="
                    bg-red-600
                    px-4
                    py-2
                    rounded-xl
                    "
                >
                    Hapus
                </a>

            </td>

        </tr>

        """

    return f"""

    <!DOCTYPE html>

    <html>

    <head>

        <title>
            ADMIN PANEL
        </title>

        <script src="https://cdn.tailwindcss.com"></script>

    </head>

    <body class="bg-slate-950 text-white">

        <div class="max-w-7xl mx-auto p-10">

            <div class="
                flex
                justify-between
                items-center
                mb-10
            ">

                <div>

                    <h1 class="text-5xl font-bold">
                        ADMIN PANEL
                    </h1>

                    <p class="text-slate-400 mt-2">
                        FUAD Digital Information
                    </p>

                </div>

                <a
                    href="/"
                    target="_blank"
                    class="
                    bg-blue-600
                    px-6
                    py-4
                    rounded-2xl
                    "
                >
                    Open TV Display
                </a>

            </div>

            <form
                action="/tambah"
                method="post"
                enctype="multipart/form-data"
                class="
                bg-slate-900
                p-8
                rounded-3xl
                grid
                grid-cols-1
                md:grid-cols-2
                gap-6
                mb-10
                "
            >

                <input
                    name="judul"
                    placeholder="Judul Kegiatan"
                    required
                    class="
                    bg-slate-800
                    p-4
                    rounded-2xl
                    "
                >

                <input
                    type="date"
                    name="tanggal"
                    required
                    class="
                    bg-slate-800
                    p-4
                    rounded-2xl
                    "
                >

                <input
                    name="waktu"
                    placeholder="08:00 WIB"
                    required
                    class="
                    bg-slate-800
                    p-4
                    rounded-2xl
                    "
                >

                <input
                    name="tempat"
                    placeholder="Tempat Kegiatan"
                    required
                    class="
                    bg-slate-800
                    p-4
                    rounded-2xl
                    "
                >

                <textarea
                    name="running_text"
                    class="
                    bg-slate-800
                    p-4
                    rounded-2xl
                    md:col-span-2
                    h-32
                    "
                >{settings["running_text"]}</textarea>

                <input
                    type="file"
                    name="banner"
                    required
                    class="
                    bg-slate-800
                    p-4
                    rounded-2xl
                    md:col-span-2
                    "
                >

                <button
                    class="
                    bg-blue-600
                    hover:bg-blue-700
                    p-4
                    rounded-2xl
                    text-xl
                    font-bold
                    md:col-span-2
                    "
                >
                    Simpan Kegiatan
                </button>

            </form>

            <div class="
                bg-slate-900
                p-8
                rounded-3xl
                overflow-auto
            ">

                <table class="w-full">

                    <thead>

                        <tr class="
                            border-b
                            border-slate-700
                        ">

                            <th class="p-4">Banner</th>
                            <th class="p-4">Judul</th>
                            <th class="p-4">Tanggal</th>
                            <th class="p-4">Hari</th>
                            <th class="p-4">Waktu</th>
                            <th class="p-4">Tempat</th>
                            <th class="p-4">Aksi</th>

                        </tr>

                    </thead>

                    <tbody>

                        {rows}

                    </tbody>

                </table>

            </div>

        </div>

    </body>

    </html>

    """


# =====================================
# TAMBAH
# =====================================

@app.post("/tambah")
async def tambah(

    judul: str = Form(...),

    tanggal: str = Form(...),

    waktu: str = Form(...),

    tempat: str = Form(...),

    running_text: str = Form(...),

    banner: UploadFile = File(...)
):

    tanggal_obj = datetime.strptime(
        tanggal,
        "%Y-%m-%d"
    )

    hari_list = [

        "Senin",
        "Selasa",
        "Rabu",
        "Kamis",
        "Jumat",
        "Sabtu",
        "Minggu"
    ]

    hari = hari_list[
        tanggal_obj.weekday()
    ]

    filename = banner.filename

    filepath = f"{UPLOAD_FOLDER}/{filename}"

    with open(filepath, "wb") as buffer:

        shutil.copyfileobj(
            banner.file,
            buffer
        )

    db = SessionLocal()

    kegiatan = Kegiatan(

        judul=judul,

        tanggal=tanggal,

        hari=hari,

        waktu=waktu,

        tempat=tempat,

        banner=filename
    )

    db.add(kegiatan)

    db.commit()

    db.close()

    save_settings({

        "running_text":
        running_text
    })

    return RedirectResponse(
        url="/admin",
        status_code=303
    )


# =====================================
# HAPUS
# =====================================

@app.get("/hapus/{id}")
def hapus(id: int):

    db = SessionLocal()

    kegiatan = db.query(Kegiatan).filter(
        Kegiatan.id == id
    ).first()

    if kegiatan:

        db.delete(kegiatan)

        db.commit()

    db.close()

    return RedirectResponse(
        url="/admin",
        status_code=303
    )