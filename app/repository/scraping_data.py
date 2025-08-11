
from typing import Any, Dict, List
from app.database import db

def list_SUPERCIAS_scraping_data(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                                 order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "SUPERCIAS_scraping_data",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )


def get_one_SUPERCIAS_scraping_data(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("SUPERCIAS_scraping_data", filters)

def create_SUPERCIAS_scraping_data(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("SUPERCIAS_scraping_data", data_rows)

def update_SUPERCIAS_scraping_data(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("SUPERCIAS_scraping_data", id, new_values)

def delete_SUPERCIAS_scraping_data(ids: List[int]) -> int:
    return db.delete_many("SUPERCIAS_scraping_data", ids)



def list_SERCOP_scraping_data(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                              order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "SERCOP_scraping_data",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )

def get_one_SERCOP_scraping_data(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("SERCOP_scraping_data", filters)

def create_SERCOP_scraping_data(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("SERCOP_scraping_data", data_rows)

def update_SERCOP_scraping_data(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("SERCOP_scraping_data", id, new_values)

def delete_SERCOP_scraping_data(ids: List[int]) -> int:
    return db.delete_many("SERCOP_scraping_data", ids)

def get_one_SERCOP_providers_scraping_data(filters: Dict[str, str]) -> Dict[str, Any]:
    return db.get_one("SERCOP_providers_scraping_data", filters)


def list_SERCOP_providers_scraping_data(fields: List[str], filters: Dict[str, str], order_by='updated_at', 
                                        order_dir='ASC', limit=50, page=1) -> db.PagedResource:
    return db.list_all(
        "SERCOP_providers_scraping_data",
        fields,
        filters,
        order_by,
        order_dir,
        limit,
        page,
    )

def create_SERCOP_providers_scraping_data(data_rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return db.create_many("SERCOP_providers_scraping_data", data_rows)

def update_SERCOP_providers_scraping_data(id: int, new_values: Dict[str, Any]) -> Dict[str, Any]:
    return db.update_one("SERCOP_providers_scraping_data", id, new_values)

def delete_SERCOP_providers_scraping_data(ids: List[int]) -> int:
    return db.delete_many("SERCOP_providers_scraping_data", ids)