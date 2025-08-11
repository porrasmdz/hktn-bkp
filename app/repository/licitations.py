
from typing import Any, Dict, List, Tuple
from app.database import db

def list_licitation_profiles(fields: List[str], filters: Dict[str, str], order_by='updated_at',
                             order_dir='ASC', limit: int = 50, page: int = 1) -> db.PagedResource:
    return db.list_all(
        "licitation_profiles",
        fields=fields,
        filters=filters,
        order_by=order_by,
        order_dir=order_dir,
        limit=limit,
        page=page
    )

def get_one_licitation_profiles(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("licitation_profiles", filters)

def create_licitation_profiles(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("licitation_profiles", data_rows)

def update_licitation_profiles(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("licitation_profiles", id, new_values)

def delete_licitation_profiles(ids: List[int]) -> int:
    return db.delete_many("licitation_profiles", ids)


def list_licitation_dates(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                          order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "licitation_dates",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )

def get_one_licitation_dates(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("licitation_dates", filters)

def create_licitation_dates(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("licitation_dates", data_rows)

def update_licitation_dates(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("licitation_dates", id, new_values)

def delete_licitation_dates(ids: List[int]) -> int:
    return db.delete_many("licitation_dates", ids)


def list_licitation_products(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                             order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "licitation_products",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )

def get_one_licitation_products(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("licitation_products", filters)

def create_licitation_products(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("licitation_products", data_rows)

def update_licitation_products(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("licitation_products", id, new_values)

def delete_licitation_products(ids: List[int]) -> int:
    return db.delete_many("licitation_products", ids)


def list_licitation_requirements(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                                 order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "licitation_requirements",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )

def get_one_licitation_requirements(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("licitation_requirements", filters)

def create_licitation_requirements(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("licitation_requirements", data_rows)

def update_licitation_requirements(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("licitation_requirements", id, new_values)

def delete_licitation_requirements(ids: List[int]) -> int:
    return db.delete_many("licitation_requirements", ids)


def list_licitation_files(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                          order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "licitation_files",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )

def get_one_licitation_files(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("licitation_files", filters)

def create_licitation_files(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("licitation_files", data_rows)

def update_licitation_files(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("licitation_files", id, new_values)

def delete_licitation_files(ids: List[int]) -> int:
    return db.delete_many("licitation_files", ids)