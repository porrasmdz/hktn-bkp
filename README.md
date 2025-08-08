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
streamlit==1.29.0
langchain==0.1.0
langchain-openai==0.0.5
openai==1.6.1
pdfplumber==0.10.3
pandas==2.1.4
requests==2.31.0
python-dotenv==1.0.0
plotly==5.17.0
```

**Solo 9 librerías** - Máxima simplicidad para hackathon