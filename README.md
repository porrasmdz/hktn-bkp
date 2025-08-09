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

### 5.2. Lectura y Extracción de Texto Básica
Leer y extraer texto estructurado de los documentos PDF (pliegos, propuestas, contratos).
- Extraer información clave: condiciones legales, requisitos técnicos, condiciones económicas.
- Asegurarse de manejar tablas, campos clave y contenido no estructurado.

### 5.3. Clasificación de Secciones Clave
Clasificar el texto extraído en las siguientes secciones clave:
- **Condiciones Legales**: Garantías, plazos, multas.
- **Requisitos Técnicos**: Materiales, procesos, tiempos.
- **Condiciones Económicas**: Presupuestos, formas de pago.

### 5.4. Detección de Inconsistencias Básicas
Detectar vacíos y contradicciones en las propuestas:
- Comparar presupuestos, plazos, y condiciones con los pliegos de condiciones.
- Validar que el contrato final refleja lo estipulado en los pliegos.

### 5.5. Comparación de Propuestas
Generar un resumen comparativo entre las propuestas de los oferentes.
- Evaluar qué propuesta cumple más requisitos y presenta menos riesgos.
- Identificar diferencias clave en presupuestos, plazos y condiciones.

### 5.6. Recomendaciones y Alertas Visuales
Crear alertas visuales sobre cláusulas faltantes o riesgosas.
- Usar semáforos o iconos para señalar puntos críticos en las propuestas.

### 5.7. Visualización de Resultados
Desarrollar el dashboard comparativo para visualizar las diferencias clave entre las propuestas.
- Mostrar presupuestos, plazos y condiciones de los oferentes de manera clara.

---

## 6. Stack Tecnológico Recomendado

### 🏗️ **Backend Simplificado**
- **Streamlit** - App web todo-en-uno
- **SQLite** - Almacenamiento local (opcional)

### 🤖 **IA Mínima**
- **OpenAI GPT-4** - Análisis y clasificación
- **LangChain** - Chains básicos
- **pdfplumber** - Extracción de PDFs

### 📊 **Visualización**
- **Streamlit nativo** - Interface integrada
- **Plotly** - Gráficos básicos
- **Pandas** - Manipulación de datos

### 🌐 **APIs**
- **requests** - Solo para validar RUC

---

## 7. Arquitectura Simplificada para Hackathon

### 🤖 **Agente Único: Document Analyzer**
**Funciones integradas**:
- ✅ Extracción de texto de PDFs  
- 📋 Clasificación en secciones (Legal/Técnica/Económica)
- 🔍 Validación RUC básica
- 🚨 Detección de inconsistencias simples
- 📊 Comparación entre propuestas
- 📈 Generación de dashboard básico

**Stack mínimo**:
- `pdfplumber` → Extrae texto
- `langchain + openai` → Procesa y clasifica todo
- `streamlit` → Muestra resultados
- `requests` → Valida RUC

---

## 8. Cronograma Simplificado

| Fase | Actividad | Duración | Prioridad |
|------|-----------|----------|-----------|
| 1 | Setup + extracción PDFs básica | 3h | 🔴 Alta |
| 2 | Agente único con clasificación | 4h | 🔴 Alta |
| 3 | Validación RUC simple | 2h | 🟡 Media |
| 4 | Dashboard básico en Streamlit | 4h | 🔴 Alta |
| 5 | Integración y demo | 2h | 🟡 Media |
| 6 | Pitch y documentación | 1h | 🟢 Baja |

**Total estimado**: 16 horas de desarrollo

---

## 9. Stack Mínimo para Hackathon

```python
# Esenciales únicamente
# ai_litigation_agent_wizard

Sistema IA para análisis de documentos de licitación: RAG (Chroma) + herramientas MCP + ontología JSON. Diseño simple, elegante y escalable a multi-agente.

## Arquitectura por capas (MVC ligero)
- Views (UI): Streamlit demo, sin lógica de negocio.
- Controllers: orquestan MCP(pdf) → RAG(ingesta) → Agent(LLM+Tools) → Repository(SQLite).
- Agents: LangChain + OpenAI (function-calling) con tools:
   - doc_retriever (RAG, doc actual), standard_retriever (RAG, estándar),
   - mcp_validate_ruc, mcp_search (MCP).
   - Política: checklist de herramientas, citas [doc|std], “sin evidencia” cuando aplique.
- Services: mcp_pdf (extracción), rag (Chroma+Embeddings), mcp_tools (RUC/Search).
- Repository: SQLite para historial (analyses, comparisons). Chroma persiste aparte (.chroma).
- Ontología: JSON para guiar intención y etiquetar secciones en RAG.

## Flujos
1) Ingesta estándar
- Subir PDF → mcp_pdf → texto → rag.ingest(meta: tipo=standard, version=VX).

2) Analizar documento
- Subir PDF → mcp_pdf → texto → rag.ingest(meta: tipo=pliego|propuesta|contrato).
- Agent usa doc_retriever (+standard si aplica), mcp_validate_ruc si hay RUC, mcp_search opcional.
- Salida con citas y checklist. Persistencia en SQLite.

3) Comparar propuestas (A vs B)
- Subir A/B → mcp_pdf → textos → rag.ingest A/B.
- Agent usa doc_retriever_a/b (+ standard). Salida tabla de diferencias + checklist.

## Ontología (JSON)
- Uso: en prompt del sistema, en heurística de etiquetado “section” y como hints en tools.
- Ejemplo:
```json
{
   "sections": { "Legal": ["garantía","multa"], "Técnica": ["materiales"], "Económica": ["presupuesto"] },
   "entities": ["Contratista","RUC","Garantía"],
   "relations": ["requiere","contradice","cumple_con","desvía_de_estándar"],
   "tool_hints": { "mcp_validate_ruc": ["RUC"], "mcp_search": ["norma","ley"] }
}
```

## Reducción de alucinaciones
- RAG con filtros por metadatos (doc_id, tipo, version, section).
- Citas obligatorias [doc|std], “sin evidencia” si no se encuentra soporte.
- Nota de verificación automática si faltan citas.

## .env
- OPENAI_API_KEY, OPENAI_MODEL, EMBEDDING_MODEL
- MCP_PDF_URL, MCP_VALIDATE_RUC_URL, MCP_SEARCH_URL
- CHROMA_PERSIST_DIR, CHROMA_COLLECTION
- DATABASE_PATH, MAX_UPLOAD_SIZE_MB, SUPPORTED_FILE_TYPES

## Instalación (Windows)
- python -m venv .venv && .\.venv\Scripts\activate
- pip install -r requirements.txt
- copy .env.example .env
- streamlit run src/views/app.py

## Escalabilidad a multi-agente (futuro)
- Fabrica de agentes con tools inyectables; Router/Registry para agentes Legal/Técnico/Económico sin tocar services/controllers.