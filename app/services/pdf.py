from io import BytesIO
from pypdf import PdfReader

def extract_text_by_page(path: str, document_id: str) -> list:
    """
    Extrae el texto de cada página del PDF y genera un JSON con las claves `id`, `page`, y `contenido` por cada página.
    
    :param path: Ruta al archivo PDF (relativa o absoluta).
    :param document_id: ID del documento para identificarlo en los JSONs generados.
    :return: Lista de diccionarios (JSONs) donde cada diccionario tiene la estructura `id`, `page`, `contenido`.
    :raises Exception: Si ocurre un error de lectura o parseo.
    """
    try:
        with open(path, "rb") as f:
            pdf_bytes = f.read()

        reader = PdfReader(BytesIO(pdf_bytes))

        pages_json = []

        # Iterar por cada página del PDF
        for page_number, page in enumerate(reader.pages, start=1):
            if(page_number > 1):
                return pages_json
            try:
                # Extraer texto de la página
                content = page.extract_text() or ""
            except Exception:
                content = ""  # Si ocurre un error al extraer texto, dejamos el contenido vacío
            
            # Crear el JSON para esa página
            page_json = {
                "id": f"{document_id}_{page_number}",  # ID único basado en el document_id y número de página
                "page": page_number,
                "contenido": content.strip()  # El contenido de la página
            }
            
            # Agregar el JSON a la lista de resultados
            pages_json.append(page_json)

        # Si no se extrajo texto de ninguna página, levantar una excepción
        if not pages_json:
            raise Exception("El PDF no contiene texto extraíble.")

        return pages_json

    except FileNotFoundError:
        raise Exception(f"El archivo PDF no se encuentra en la ruta: {path}.")
    except IsADirectoryError:
        raise Exception(f"La ruta '{path}' corresponde a un directorio, no a un archivo PDF.")
    except PermissionError:
        raise Exception(f"No se tienen permisos suficientes para acceder al archivo PDF en la ruta: {path}.")
    except Exception as e:
        # Cualquier otro error general
        raise Exception(f"Error inesperado al procesar el archivo PDF: {e}")