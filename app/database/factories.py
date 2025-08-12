from datetime import datetime
import json
import time
import sqlite3

import pandas as pd
from migrations import SCHEMA

def importar_csv_a_supercias(path_csv, db_path="app.db"):
    # Leer CSV con separador ;
    df = pd.read_csv(path_csv, sep=";")

    # Conexión SQLite
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    for _, row in df.iterrows():
        ruc = str(row['RUC']).strip()  # Asegura que RUC sea string limpio
        # Tomar todas las columnas menos 'RUC'
        data_dict = row.drop('RUC').to_dict()
        # Convertir a JSON string
        data_json = json.dumps(data_dict, ensure_ascii=False)

        # Insertar en la tabla
        cur.execute("""
            INSERT INTO SUPERCIAS_scraping_data (ruc, data) VALUES (?, ?)
        """, (ruc, data_json))

    conn.commit()
    conn.close()

licitation_profile_factory = [{
    "id": 1,
    "entity": "GOBIERNO AUTÓNOMO DESCENTRALIZADO MUNICIPAL DEL CANTÓN BOLÍVAR",
    "modality": "Servicio",
    "code": "FI-GADM-CB-2025-002",
    "status": "Socialización, Preguntas, Respuestas y Aclaraciones",
    "object": "CONTRATACIÓN DEL SERVICIO EXTERNALIZADO DE ALIMENTACIÓN 1 INGESTA DEL PROYECTO DE COOPERACIÓN DE ADULTOS MAYORES EN LA MODALIDAD ESPACIOS ACTIVOS CON ALIMENTACIÓN",
    "reference_budget": 12150.00,
    "country": "Ecuador",
    "province": "CARCHI",
    "city": "BOLIVAR",
    "canton": "BOLIVAR",
    "address": "--",
    "responsible_name": "Lady Correa",
    "responsible_email": "ladydianacorrea92@gmail.com",
    "reference_link": "https://www.compraspublicas.gob.ec/ProcesoContratacion/compras/PC/informacionProcesoContratacion2.cpe?idSoliCompra=-kuzWBrFaJFAeKLKKEYj_PqDdkGsD9Uk6Up-2FoZllY,",
    "created_at": int(time.time()),
    "updated_at": int(time.time())
}
]
licitation_date_factory = [{
    "id": 1,
    "licitation_id": 1,
    "name": "Fecha de Publicación y Convocatoria",
    "start_date": int(datetime.strptime("2025-08-01 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-08 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},{
    "id": 2,
    "licitation_id": 1,
    "name": "Fecha Límite de Socialización, Preguntas, Respuestas y Aclaraciones.",
    "start_date": int(datetime.strptime("2025-08-08 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-14 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},
{
    "id": 3,
    "licitation_id": 1,
    "name": "Fecha Límite de Adhesión a las especificaciones técnicas o términos de referencia y condiciones económicas.",
    "start_date": int(datetime.strptime("2025-08-14 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-19 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},
{
    "id": 4,
    "licitation_id": 1,
    "name": "Fecha Límite solicitar Convalidación.",
    "start_date": int(datetime.strptime("2025-08-19 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-20 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
}, {
    "id": 5,
    "licitation_id": 1,
    "name": "Fecha Límite respuesta Convalidación	",
    "start_date": int(datetime.strptime("2025-08-20 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-22 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},{
    "id": 6,
    "licitation_id": 1,
    "name": "Fecha Límite de Verificación de cumplimiento de requisitos mínimos.",
    "start_date": int(datetime.strptime("2025-08-22 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-25 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},{
    "id": 7,
    "licitation_id": 1,
    "name": "Fecha Límite de Adjudicación.",
    "start_date": int(datetime.strptime("2025-08-25 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "end_date": int(datetime.strptime("2025-08-28 17:00:00", "%Y-%m-%d %H:%M:%S").timestamp()),
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},]

licitation_product_factory = [{
    "id": 1,
    "licitation_id": 1,
    "name": "SERVICIOS DE TRANSPORTE CON CAMIONETAS DOBLE CABINA MENOR A 3,5 TONELADAS CON CONDUCTOR",
    "product_code": "641000023",
    "description": None,
    "measure_unit": "Unidad",
    "amount": 30,
    "price": 72.50,
    "subtotal": 2175.00,
    "created_at": int(time.time()),
    "updated_at": int(time.time())
}]

licitation_file_factory = [{
    "id": 1,
    "licitation_id": 1,
    "path": "uploads/licitations/sample1.pdf",
    "vector_db_filter": "sample1.pdf",
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},{
    "id": 2,
    "licitation_id": 1,
    "path": "uploads/licitations/sample2.pdf",
    "vector_db_filter": "sample2.pdf",
    "created_at": int(time.time()),
    "updated_at": int(time.time())
},{
    "id": 3,
    "licitation_id": 1,
    "path": "uploads/licitations/sample3.pdf",
    "vector_db_filter": "sample3.pdf",
    "created_at": int(time.time()),
    "updated_at": int(time.time())
}]

conn = sqlite3.connect("app.db")
cur = conn.cursor()

def ensure_db(path: str | None = None):
    db_path = "app.db"
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(SCHEMA)
        conn.commit()
    finally:
        conn.close()
ensure_db()
# Insert licitation_profiles
cur.executemany("""
INSERT INTO licitation_profiles (
    id, entity, modality, code, status, object, reference_budget, country, province, city, canton,
    address, responsible_name, responsible_email, reference_link, created_at, updated_at
) VALUES (
    :id, :entity, :modality, :code, :status, :object, :reference_budget, :country, :province, :city, :canton,
    :address, :responsible_name, :responsible_email, :reference_link, :created_at, :updated_at
)
""", licitation_profile_factory)

# Insert licitation_dates
cur.executemany("""
INSERT INTO licitation_dates (
    id, licitation_id, name, start_date, end_date, created_at, updated_at
) VALUES (
    :id, :licitation_id, :name, :start_date, :end_date, :created_at, :updated_at
)
""", licitation_date_factory)

# Insert licitation_products
cur.executemany("""
INSERT INTO licitation_products (
    id, licitation_id, name, product_code, description, measure_unit, amount, created_at, updated_at
) VALUES (
    :id, :licitation_id, :name, :product_code, :description, :measure_unit, :amount, :created_at, :updated_at
)
""", licitation_product_factory)

# Insert licitation_files
cur.executemany("""
INSERT INTO licitation_files (
    id, licitation_id, path, vector_db_filter, created_at, updated_at
) VALUES (
    :id, :licitation_id, :path, :vector_db_filter, :created_at, :updated_at
)
""", licitation_file_factory)

# Guardar cambios
conn.commit()
conn.close()



importar_csv_a_supercias("app/database/directorio_companias.csv")