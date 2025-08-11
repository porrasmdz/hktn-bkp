from __future__ import annotations
from typing import Optional
import os
import uuid
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, EmailStr

from src.repository import db as repo
from src.controllers.agent_controller import analyze_pdf
from src.controllers.eval_controller import evaluate_proposal_against_checklist
from src.services.risks import assess_risks_and_suggestions

app = FastAPI(title="SIGLO API")


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    ruc: str
    role: str = "oferente"  # or "licitador"


@app.on_event("startup")
def _startup():
    repo.ensure_db()


@app.post("/users", status_code=201)
def create_user(u: UserCreate):
    if not (len(u.ruc) >= 10 and u.ruc.isdigit()):
        raise HTTPException(400, detail="RUC con formato inválido")
    user_id = repo.create_user(u.email, u.password, u.role)
    company_id = repo.create_company(u.ruc, owner_id=user_id)
    return {"user_id": user_id, "company_id": company_id}


@app.post("/licitations")
def create_licitation(payload: dict):
    lic_id = repo.create_licitation(payload)
    return {"licitation_id": lic_id}


@app.get("/licitations")
def list_licitations(q: Optional[str] = None):
    return repo.list_licitations(q=q)


@app.get("/licitations/{lic_id}")
def get_licitation(lic_id: int):
    l = repo.get_licitation(lic_id)
    if not l:
        raise HTTPException(404)
    return l

'''@app.post("/proposals/analyze")
async def analyze_proposal(
    licitation_id: int = Form(...),
    company_id: int = Form(...),
    file: UploadFile = File(...),
):
    if file.content_type != "application/pdf":
        raise HTTPException(400, detail="Solo PDF")
    data = await file.read()
    # Persist file for later download
    uploads_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "uploads"))
    os.makedirs(uploads_dir, exist_ok=True)
    unique_name = f"{uuid.uuid4().hex}_{file.filename}"
    save_path = os.path.join(uploads_dir, unique_name)
    with open(save_path, "wb") as f:
        f.write(data)

    out = analyze_pdf(data, file.filename, tipo="propuesta")
    eval_res = evaluate_proposal_against_checklist(out)
    score = int(eval_res.get("score", 0))
    prop_id = repo.create_proposal(licitation_id, company_id, out, score=score, file_name=file.filename, file_path=save_path)
    repo.save_requirements_from_eval(licitation_id, prop_id, eval_res)
    return {"proposal_id": prop_id, "analysis": out, "evaluation": eval_res}'''

@app.post("/proposals/analyze")
async def analyze_proposal(
    licitation_id: int = Form(...),
    company_id: int = Form(...),
    file: UploadFile = File(...),
):
    if file.content_type != "application/pdf":
        raise HTTPException(400, detail="Solo PDF")

    data = await file.read()

    uploads_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "uploads/proposers"))
    os.makedirs(uploads_dir, exist_ok=True)

    name, ext = os.path.splitext(file.filename)
    save_path = os.path.join(uploads_dir, file.filename)
    count = 1

    while os.path.exists(save_path):
        save_path = os.path.join(uploads_dir, f"{name}({count}){ext}")
        count += 1

    with open(save_path, "wb") as f:
        f.write(data)

    out = analyze_pdf(data, file.filename, tipo="propuesta")
    eval_res = evaluate_proposal_against_checklist(out)
    score = int(eval_res.get("score", 0))

    prop_id = repo.create_proposal(
        licitation_id, company_id, out, score=score,
        file_name=os.path.basename(save_path), file_path=save_path
    )
    repo.save_requirements_from_eval(licitation_id, prop_id, eval_res)

    return {"proposal_id": prop_id, "analysis": out, "evaluation": eval_res}



@app.get("/licitations/{lic_id}/ranking")
def get_ranking(lic_id: int):
    return repo.list_top_proposals(lic_id, top_n=5)


@app.get("/proposals/{proposal_id}/download")
def download_proposal(proposal_id: int):
    path, name = repo.get_proposal_file_path(proposal_id)
    if not path:
        raise HTTPException(404)
    return FileResponse(path, filename=name)


class RisksBody(BaseModel):
    analysis: str


@app.post("/proposals/risks")
def proposals_risks(body: RisksBody):
    if not body.analysis or len(body.analysis) < 40:
        raise HTTPException(400, detail="analysis muy corto o vacío")
    return assess_risks_and_suggestions(body.analysis)
