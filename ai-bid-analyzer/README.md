# Proyecto: Sistema IA para Análisis de Documentos de Licitación

## 1. Objetivo del Proyecto

Diseñar una solución IA para automatizar el análisis de documentos involucrados en los procesos de licitación (pliegos, propuestas y contratos). El objetivo es:

- Reducir errores humanos.
- Detectar riesgos legales o técnicos.
- Acelerar las revisiones.
- Facilitar la comparación objetiva entre oferentes.

---

## 2. Estructura del Proyecto

El proyecto está organizado en las siguientes carpetas y archivos:

```
ai-bid-analyzer
├── src
│   ├── app.py
│   ├── agents
│   │   └── document_analyzer.py
│   ├── services
│   │   ├── pdf_extraction.py
│   │   ├── classification.py
│   │   ├── inconsistency_detection.py
│   │   ├── comparison.py
│   │   ├── ruc_validation.py
│   │   └── mpc_client.py
│   ├── ui
│   │   ├── dashboard.py
│   │   └── components.py
│   └── types
│       └── index.py
├── config
│   ├── settings.py
│   └── mpc.yaml
├── prompts
│   ├── classify_sections.txt
│   └── detect_inconsistencies.txt
├── docs
│   ├── report_template.md
│   └── pitch_outline.md
├── tests
│   ├── test_pdf_extraction.py
│   ├── test_classification.py
│   ├── test_ruc_validation.py
│   └── test_comparison.py
├── data
│   ├── inputs
│   │   ├── pliegos
│   │   └── contratos
│   └── outputs
│       ├── analyses
│       └── comparisons
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## 3. Elementos Clave a Considerar

### Funcionalidades Principales

1. **Lectura y Extracción de Texto**: Habilitar la lectura automática de documentos PDF y extraer texto estructurado.
2. **Clasificación de Secciones**: Clasificar el texto extraído en condiciones legales, requisitos técnicos y condiciones económicas.
3. **Validación del RUC**: Verificar la validez del RUC del contratista a través de un servicio externo.
4. **Detección de Inconsistencias**: Identificar vacíos y contradicciones en las propuestas.
5. **Comparación de Propuestas**: Generar un resumen comparativo entre las propuestas de los oferentes.
6. **Visualización de Resultados**: Desarrollar un dashboard para visualizar las diferencias clave entre las propuestas.

---

## 4. Requisitos del Sistema

### Stack Tecnológico Recomendado

- **Backend**: Streamlit, SQLite (opcional)
- **IA**: OpenAI GPT-4, LangChain, pdfplumber
- **Visualización**: Streamlit nativo, Plotly, Pandas
- **APIs**: requests para validar RUC

---

## 5. Instalación y Configuración

1. Clona el repositorio:
   ```
   git clone <URL del repositorio>
   cd ai-bid-analyzer
   ```

2. Crea un entorno virtual y activa:
   ```
   python -m venv venv
   source venv/bin/activate  # En Windows usa `venv\Scripts\activate`
   ```

3. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```

4. Configura las variables de entorno en un archivo `.env` basado en `.env.example`.

---

## 6. Ejecución del Proyecto

Para iniciar la aplicación, ejecuta el siguiente comando:

```
streamlit run src/app.py
```

---

## 7. Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o envía un pull request para discutir cambios.

---

## 8. Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo LICENSE para más detalles.