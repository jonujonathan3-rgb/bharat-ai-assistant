from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import re

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Bharat AI Assistant", version="0.1.0",
              description="A transparent, source-linked prototype for discovering Indian public services.")

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)

KB = [
    {
        "title": "Aadhaar services",
        "keywords": ["aadhaar", "uidai", "update aadhaar", "aadhar"],
        "answer": "For Aadhaar-related services such as updates and status checks, use UIDAI's official website. Check the current instructions and whether your service requires an appointment or an Aadhaar Seva Kendra visit.",
        "url": "https://uidai.gov.in/",
        "label": "UIDAI official website",
        "category": "Identity"
    },
    {
        "title": "Passport services",
        "keywords": ["passport", "renew passport", "new passport", "passport seva"],
        "answer": "For a new passport, renewal, application status, or appointment information, use the Passport Seva portal. Follow the latest document checklist shown for your application type.",
        "url": "https://www.passportindia.gov.in/",
        "label": "Passport Seva",
        "category": "Travel"
    },
    {
        "title": "DigiLocker",
        "keywords": ["digilocker", "digital documents", "documents online", "marksheet"],
        "answer": "DigiLocker lets users access and share documents issued by participating organisations. Sign in only through the official service and check whether the document issuer is supported.",
        "url": "https://www.digilocker.gov.in/",
        "label": "DigiLocker",
        "category": "Digital services"
    },
    {
        "title": "Scholarships",
        "keywords": ["scholarship", "student scholarship", "national scholarship", "nsp"],
        "answer": "The National Scholarship Portal is a government platform for listed scholarship schemes. Eligibility, dates, and required documents vary by scheme, so verify each scheme's current details before applying.",
        "url": "https://scholarships.gov.in/",
        "label": "National Scholarship Portal",
        "category": "Education"
    },
    {
        "title": "Farmer schemes",
        "keywords": ["farmer", "kisan", "pm kisan", "pm-kisan", "agriculture"],
        "answer": "For PM-KISAN information, beneficiary status, and scheme updates, use the official PM-KISAN portal. Check current eligibility and announcements there; do not rely on forwarded messages.",
        "url": "https://pmkisan.gov.in/",
        "label": "PM-KISAN",
        "category": "Agriculture"
    },
    {
        "title": "Government scheme discovery",
        "keywords": ["government scheme", "scheme", "yojana", "benefits", "eligibility"],
        "answer": "MyScheme helps people discover government schemes based on information they provide. Treat the results as a starting point and confirm eligibility and application steps on the department's official website.",
        "url": "https://www.myscheme.gov.in/",
        "label": "MyScheme portal",
        "category": "Schemes"
    },
    {
        "title": "Public grievances",
        "keywords": ["complaint", "grievance", "complain", "pg portal", "public grievance"],
        "answer": "For eligible central-government public grievances, the CPGRAMS portal provides an online submission and tracking process. Check the portal's scope and instructions before submitting.",
        "url": "https://pgportal.gov.in/",
        "label": "CPGRAMS",
        "category": "Public services"
    },
    {
        "title": "Cybercrime reporting",
        "keywords": ["cybercrime", "online fraud", "cyber fraud", "scam", "fraud"],
        "answer": "For reporting cybercrime in India, use the National Cyber Crime Reporting Portal. If there is immediate danger or an urgent financial fraud, contact the appropriate official emergency or banking channel promptly.",
        "url": "https://cybercrime.gov.in/",
        "label": "National Cyber Crime Reporting Portal",
        "category": "Safety"
    },
    {
        "title": "India government information",
        "keywords": ["india portal", "government website", "india gov", "services"],
        "answer": "The National Portal of India is a directory and starting point for information about government services, departments, and public resources.",
        "url": "https://www.india.gov.in/",
        "label": "National Portal of India",
        "category": "Information"
    }
]

def find_answer(message: str):
    q = re.sub(r"[^a-z0-9\s-]", " ", message.lower())
    q = " ".join(q.split())
    scored = []
    for item in KB:
        score = 0
        for keyword in item["keywords"]:
            k = keyword.lower()
            if k in q:
                score += max(1, len(k.split()))
        if score:
            scored.append((score, item))
    if not scored:
        return {
            "answer": "I don't have a reliable answer for that yet. Try asking about Aadhaar, passports, DigiLocker, scholarships, farmer schemes, government schemes, public grievances, or cybercrime reporting. You can also browse the National Portal of India.",
            "title": "Let's find the right official source",
            "url": "https://www.india.gov.in/",
            "label": "National Portal of India",
            "category": "General",
            "matched": False
        }
    item = sorted(scored, key=lambda x: x[0], reverse=True)[0][1]
    return {**item, "matched": True}

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "Bharat AI Assistant", "mode": "curated knowledge-base prototype"}

@app.post("/api/chat")
def chat(payload: ChatRequest):
    result = find_answer(payload.message)
    return result
