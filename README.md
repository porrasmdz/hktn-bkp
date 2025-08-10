# Docs de Información y Documentación: https://docs.google.com/document/d/1CnZ458AMz_fTvjSzYZlj9kzHgPD2BMzr7eZ9inGuTGI/edit?tab=t.0
# Sheets de Requerimientos: https://docs.google.com/spreadsheets/d/1gcYLzk28oNknS2nv1f1iruGlzLZB18JvWpRTqJBFfCU/edit?gid=0#gid=0

# Proyecto: Sistema IA para Análisis de Documentos de Licitación

## 1. Objetivo del Proyecto

Diseñar una solución IA para automatizar el análisis de documentos involucrados en los procesos de licitación (pliegos, propuestas y contratos). El objetivo es:

- Reducir errores humanos.
- Detectar riesgos legales o técnicos.
- Acelerar las revisiones.
- Facilitar la comparación objetiva entre oferentes.

---

## 2. Lo que debes entregar:

### 2.1. Demo Funcional Web
- **Funcionalidad**: Plataforma para cargar PDF (pliegos, propuestas, contratos) y visualizar análisis.
- **Acción**: Mostrar secciones extraídas (legales, técnicas, económicas) y alertas de inconsistencias.

### 2.2. Dashboard Comparativo Interactivo
- **Funcionalidad**: Comparar propuestas entre oferentes.
- **Acción**: Visualizar diferencias en presupuestos, plazos y condiciones.

### 2.3. Informe Técnico
- **Funcionalidad**: Documento con la lógica del modelo, hallazgos y resultados de pruebas.
- **Acción**: Explicar cómo se extrajo, clasificó y validó la información de los documentos.

### 2.4. Pitch Final
- **Funcionalidad**: Presentación de máximo 10 minutos con demostración de la solución.
- **Acción**: Resumir beneficios de la automatización en el proceso de licitación.

---

## 3. Elementos Clave a Considerar Antes de Comenzar el Proyecto

### Paso 1: Lectura y Extracción de Texto Básica
- Habilitar la lectura automática de documentos PDF (pliegos, propuestas, contratos).
- Extraer texto estructurado de los documentos, asegurando que se manejen tablas, campos clave y contenido no estructurado.

### Paso 2: Clasificación de Secciones Clave
Clasificar el texto extraído en las siguientes secciones clave:
- **Condiciones Legales**: Garantías, plazos, multas.
- **Requisitos Técnicos**: Materiales, procesos, tiempos.
- **Condiciones Económicas**: Presupuestos, formas de pago.

### Paso 3: Validación del RUC del Contratista
- Verificar la validez del RUC del contratista para asegurarse de que está registrado legalmente y habilitado para el trabajo comprometido.

### Paso 4: Detección de Inconsistencias Básicas
- Detectar vacíos en las propuestas.
- Alertar sobre contradicciones en plazos, presupuestos o cláusulas.
- Validar que el contrato final coincide con lo estipulado en los pliegos de condiciones.

### Paso 5: Recomendaciones y Alertas Visuales
- Sugerir mejoras sobre cláusulas faltantes o riesgosas.
- Señalizar puntos críticos con alertas visuales (semáforos).

---

## 4. Datos de Entrada

1. **Pliegos de condiciones** (.pdf)
   - Información clave sobre los requisitos y términos de la licitación.

2. **Contratos modelo anteriores** (.pdf)
   - Contratos previos como referencia para validar las nuevas propuestas.

---

## 5. Qué debes hacer primero y en orden:

### 5.1. Validación del RUC (Fuente Externa)
Validar el RUC de los contratistas a través de un servicio externo confiable (ej. SRI en Ecuador).
- Asegurar que el RUC sea activo, que la razón social coincida y que el contratista esté habilitado para realizar el trabajo descrito en los pliegos.
- Asegurarse de manejar tablas, campos clave y contenido no estructurado.

### 5.3. Clasificación de Secciones Clave
- **Condiciones Legales**: Garantías, plazos, multas.
- **Condiciones Económicas**: Presupuestos, formas de pago.

### 5.4. Detección de Inconsistencias Básicas
Detectar vacíos y contradicciones en las propuestas:
- Comparar presupuestos, plazos, y condiciones con los pliegos de condiciones.

### 5.6. Recomendaciones y Alertas Visuales
- Mostrar presupuestos, plazos y condiciones de los oferentes de manera clara.
---

## 6. Stack Tecnológico Recomendado

### 🏗️ **Backend Simplificado**
- **Streamlit** - App web todo-en-uno
- **SQLite** - Almacenamiento local (opcional)

### 🤖 **IA Mínima**
- **OpenAI GPT-4** - Análisis y clasificación
### 📊 **Visualización**
- **Streamlit nativo** - Interface integrada
### 🌐 **APIs**
- **requests** - Solo para validar RUC


## 7. Arquitectura Simplificada para Hackathon
- ✅ Extracción de texto de PDFs  
- 🚨 Detección de inconsistencias simples
- 📊 Comparación entre propuestas
**Stack mínimo**:
- `langchain + openai` → Procesa y clasifica todo
- `streamlit` → Muestra resultados
- `requests` → Valida RUC

---

## 8. Cronograma Simplificado

| 2 | Agente único con clasificación | 4h | 🔴 Alta |
| 3 | Validación RUC simple | 2h | 🟡 Media |

**Total estimado**: 16 horas de desarrollo

```python
# ai_litigation_agent_wizard


## Arquitectura por capas (MVC ligero)
- Views (UI): Streamlit demo, sin lógica de negocio.
- Controllers: orquestan PDF local → RAG(ingesta) → Agent(LLM+Tools) → Repository(SQLite).
- Agents: LangChain + OpenAI (function-calling) con tools:
   - doc_retriever (RAG, doc actual), standard_retriever (RAG, estándar).
   - Política: checklist de herramientas, citas [doc|std], “sin evidencia” cuando aplique.
- Services: pdf (extracción local), rag (Chroma+Embeddings).
- Repository: SQLite para historial (analyses, comparisons). Chroma persiste aparte (.chroma).
- Ontología: JSON para guiar intención y etiquetar secciones en RAG.

## Flujos
1) Ingesta estándar
- Subir PDF → pdf → texto → rag.ingest(meta: tipo=standard, version=VX).

2) Analizar documento
- Subir PDF → pdf → texto → rag.ingest(meta: tipo=pliego|propuesta|contrato).
- Agent usa doc_retriever (+standard si aplica).
- Salida con citas y checklist. Persistencia en SQLite.

- Subir A/B → pdf → textos → rag.ingest A/B.
- Agent usa doc_retriever_a/b (+ standard). Salida tabla de diferencias + checklist.

## Ontología (JSON)
- Uso: en prompt del sistema, en heurística de etiquetado “section” y como hints en tools.
- Ejemplo:
```json
{
   "sections": { "Legal": ["garantía","multa"], "Técnica": ["materiales"], "Económica": ["presupuesto"] },
   "entities": ["Contratista","RUC","Garantía"],
   "relations": ["requiere","contradice","cumple_con","desvía_de_estándar"],
   "tool_hints": { "validate_ruc": ["RUC"], "search": ["norma","ley"] }
}
```

## Reducción de alucinaciones
- RAG con filtros por metadatos (doc_id, tipo, version, section).
- Citas obligatorias [doc|std], “sin evidencia” si no se encuentra soporte.
- Nota de verificación automática si faltan citas.

## .env
- OPENAI_API_KEY, OPENAI_MODEL, EMBEDDING_MODEL
- CHROMA_PERSIST_DIR, CHROMA_COLLECTION
- DATABASE_PATH, MAX_UPLOAD_SIZE_MB, SUPPORTED_FILE_TYPES

## Instalación (Windows)
- python -m venv .venv && .\.venv\Scripts\activate
- pip install -r requirements.txt
- copy .env.example .env
- streamlit run src/views/app.py

API opcional (FastAPI):
- uvicorn src.views.api:app --host %API_HOST% --port %API_PORT%

## Escalabilidad a multi-agente (futuro)
- Fabrica de agentes con tools inyectables; Router/Registry para agentes Legal/Técnico/Económico sin tocar services/controllers.