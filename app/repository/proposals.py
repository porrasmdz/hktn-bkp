
from typing import Dict, List, Tuple
from app.database import db



def list_proposal_profiles(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                          order_dir='ASC', limit: int = 50, page: int = 1) -> db.PagedResource:
    """Lista perfiles de propuestas con filtros"""
    return db.list_all(
        "proposal_profiles",
        fields=fields,
        filters=filters,
        order_by=order_by,
        order_dir=order_dir,
        limit=limit,
        page=page
    )

def list_proposal_licitation_requirements(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                                          order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "proposal_licitation_requirements",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )
