from typing import Any, Dict, List
from app.database import db

# Proposal Profiles

def list_proposal_profiles(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                          order_dir='ASC', limit: int = 50, page: int = 1) -> db.PagedResource:
    return db.list_all(
        "proposal_profiles",
        fields=fields,
        filters=filters,
        order_by=order_by,
        order_dir=order_dir,
        limit=limit,
        page=page
    )

def get_one_proposal_profile(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("proposal_profiles", filters)

def create_proposal_profiles(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("proposal_profiles", data_rows)

def update_proposal_profile(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("proposal_profiles", id, new_values)

def delete_proposal_profiles(ids: List[int]) -> int:
    return db.delete_many("proposal_profiles", ids)


# Proposal Licitation Requirements

def list_proposal_licitation_requirements(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                                          order_dir='ASC', limit: int = 50, page: int = 1) -> db.PagedResource:
    return db.list_all(
        "proposal_licitation_requirements",
        fields=fields,
        filters=filters,
        order_by=order_by,
        order_dir=order_dir,
        limit=limit,
        page=page,
    )

def get_one_proposal_licitation_requirement(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("proposal_licitation_requirements", filters)

def create_proposal_licitation_requirements(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("proposal_licitation_requirements", data_rows)

def update_proposal_licitation_requirement(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("proposal_licitation_requirements", id, new_values)

def delete_proposal_licitation_requirements(ids: List[int]) -> int:
    return db.delete_many("proposal_licitation_requirements", ids)
