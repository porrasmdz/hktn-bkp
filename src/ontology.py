from __future__ import annotations
import json
from typing import Dict, Any

DEFAULT_ONTOLOGY: Dict[str, Any] = {
    # Secciones para clasificar requisitos y documentos
    "sections": {
        "Legal": [
            "is_ruc_registered", "is_sercop_registered", "is_supercias_enabled",
            "agrees_conditions", "agrees_advances"
        ],
        "Técnica": [
            "has_materials", "has_team", "has_certs", "has_sercop_experience"
        ],
        "Económica": [
            "within_budget", "finantial_solvence", "within_location"
        ]
    },
    # Entidades relevantes del modelo lógico
    "entities": [
        "User", "CompanyProfile", "LicitationProfile", "ProposalProfile",
        "LicitationRequirement", "ProposaLicitationRequirement"
    ],
    # Relaciones clave en el proceso de licitación
    "relations": [
        "pertenece_a",           # Relación compañía-usuario
        "participa_en",          # Propuesta vinculada a licitación
        "verifica_requisito",    # Propuesta verifica un requerimiento
        "cumple_con",            # Cumplimiento de requisito
        "no_cumple_con"          # Incumplimiento
    ],
    # Herramientas o acciones que puede usar el agente
    "tool_hints": {
        "validate_ruc": ["is_ruc_registered"],
        "check_budget": ["within_budget"],
        "check_location": ["within_location"],
        "check_experience": ["has_sercop_experience"],
        "check_certifications": ["has_certs"]
    },
    # Métricas booleanas que el agente debe evaluar
    "metrics": [
        "is_ruc_registered",
        "is_sercop_registered",
        "is_supercias_enabled",
        "has_sercop_experience",
        "agrees_conditions",
        "has_materials",
        "has_team",
        "has_certs",
        "within_budget",
        "finantial_solvence",
        "within_location",
        "agrees_advances"
    ]
}

def load_ontology(json_str: str | None) -> Dict[str, Any]:
    if not json_str:
        return DEFAULT_ONTOLOGY
    try:
        data = json.loads(json_str)
        if not isinstance(data, dict):
            return DEFAULT_ONTOLOGY
        return data
    except Exception:
        return DEFAULT_ONTOLOGY


def infer_section(text: str, onto: Dict[str, Any]) -> str:
    text_l = text.lower()
    for sec, kws in onto.get("sections", {}).items():
        for kw in kws:
            if kw.lower() in text_l:
                return sec
    return "General"
