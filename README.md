# 🧠 MRI Analysis & Radiology Report Generation API

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![Pydantic](https://img.shields.io/badge/Pydantic-E91E63?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev)
[![Ollama](https://img.shields.io/badge/Ollama-black?style=for-the-badge)](https://ollama.com)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org)

An intelligent, production-ready backend service built with **FastAPI** that leverages state-of-the-art open-source LLMs (via **Ollama**) to automate the extraction of clinical findings from MRI scans and draft formal clinical radiology reports.

---

## 🌟 Key Features

*   **Multimodal MRI Analysis**: Employs vision LLMs (such as `medgemma` or `llava`) to extract findings directly from MRI image files.
*   **Self-Healing & Normalization**: The `ExtractionService` automatically normalizes, repairs, and validates erratic model outputs into structured Pydantic models.
*   **Structured Medical Data**: Automatically parses findings into strict JSON matching schemas for anatomy, abnormal findings, lesion locations, and severity.
*   **Clinical Report Drafting**: Uses a secondary text LLM (like `qwen2.5` or `llama3.2`) guided by formal clinical radiology prompts to draft objective, professional medical reports.
*   **Robust Configuration & Fallbacks**: Features a configurable `Simulation Mode` for sandbox testing and offline development when local Ollama endpoints are unreachable.
*   **Validation Layer**: Strong upload validations checking file type, dimensions, and size (up to 10MB default) to secure endpoints.

---

## 📂 Project Structure

```text
MRI REPORT GENERATION/
├── app/
│   ├── api/
│   │   └── dependencies.py         # FastAPI Dependency Injection provider for services
│   ├── models/
│   │   └── schemas.py              # Pydantic schemas for request/response validation (e.g. MRIFindings)
│   ├── prompts/
│   │   ├── medgemma_prompt.py      # Vision system & user prompts for structured findings extraction
│   │   └── report_prompt.py        # Text generation prompts for clinical report drafting
│   ├── services/
│   │   ├── upload_service.py       # Handles file upload validation and local disk storage
│   │   ├── medgemma_service.py     # Dispatches image inference tasks to the Ollama vision model
│   │   ├── extraction_service.py   # Cleans, normalizes, and validates vision model JSON output
│   │   └── report_service.py       # Drives text-generation models to draft structured reports
│   ├── utils/
│   │   └── logger.py               # Custom centralized application logging utility
│   ├── config.py                   # Dynamic configuration loader backed by pydantic-settings
│   └── main.py                     # Entry point exposing API routes and middleware
├── data/
│   └── uploads/                    # Stores uploaded MRI scans temporarily
├── .env                            # Local environment configuration
├── .gitignore                      # Git ignore file
├── requirements.txt                # Python package dependencies
└── README.md                       # Documentation
```

---

## ⚙️ Configuration (`.env`)

Configure the service behavior by updating the `.env` file in the root directory:

| Environment Variable | Type | Default Value | Description |
| :--- | :--- | :--- | :--- |
| `DEBUG` | Boolean | `True` | Enables FastAPI debug logs and detailed tracebacks. |
| `LOG_LEVEL` | String | `INFO` | Level of logging output (`DEBUG`, `INFO`, `WARNING`, `ERROR`). |
| `UPLOAD_DIR` | String | `./data/uploads` | Directory where uploaded MRI scan files are saved. |
| `MAX_UPLOAD_SIZE` | Integer | `10485760` | Maximum upload size in bytes (10MB default). |
| `OLLAMA_BASE_URL` | String | `http://localhost:11434` | The endpoint url for the local/remote Ollama instance. |
| `MEDGEMMA_MODEL` | String | `medgemma:latest` | Ollama model name to use for visual MRI interpretation. |
| `QWEN_MODEL` | String | `llama3.2:latest` | Ollama model name to use for drafting radiology reports. |
| `SIMULATION_MODE` | Boolean | `True` | If `True`, returns simulated mock data instead of calling Ollama. |

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.10+ installed. You also need [Ollama](https://ollama.com/) installed and running if you want to perform real AI analysis.

### 2. Set Up Virtual Environment
Clone this project and initialize a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows (cmd/PowerShell)
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Setup Ollama & Pull Models
If running locally (with `SIMULATION_MODE=False`), launch Ollama and pull the models specified in your `.env`:

```bash
# Pull the vision model for MRI inspection
ollama pull medgemma:latest  # or your target visual model e.g., llava

# Pull the report drafting LLM
ollama pull llama3.2:latest  # or qwen2.5
```

### 4. Running the Application
Start the FastAPI server using Uvicorn:

```bash
uvicorn app.main:app --reload
```
Once started, the interactive documentation will be available at:
*   Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
*   ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🛠️ Core Components & Code References

The application is structured into modular components:

*   **Configuration Manager**: [app/config.py](file:///c:/Users/Admin/OneDrive - CACHE DIGITECH/Desktop/MRI REPORT GENERATION/app/config.py) utilizes Pydantic-Settings to load environment-specific parameters dynamically.
*   **Dependency Injection**: [app/api/dependencies.py](file:///c:/Users/Admin/OneDrive - CACHE DIGITECH/Desktop/MRI REPORT GENERATION/app/api/dependencies.py) orchestrates and feeds services into FastAPI endpoints.
*   **Extraction & Validation Engine**: [app/services/extraction_service.py](file:///c:/Users/Admin/OneDrive - CACHE DIGITECH/Desktop/MRI REPORT GENERATION/app/services/extraction_service.py) handles sanitization (e.g. removing markdown wrappers), data normalization, self-healing of non-list results, and validating outputs using the Pydantic schemas.
*   **Prompts Repository**: System and user prompts for visual assessment and medical writing constraints are localized in [app/prompts/medgemma_prompt.py](file:///c:/Users/Admin/OneDrive - CACHE DIGITECH/Desktop/MRI REPORT GENERATION/app/prompts/medgemma_prompt.py) and [app/prompts/report_prompt.py](file:///c:/Users/Admin/OneDrive - CACHE DIGITECH/Desktop/MRI REPORT GENERATION/app/prompts/report_prompt.py).
*   **Logging Utility**: [app/utils/logger.py](file:///c:/Users/Admin/OneDrive - CACHE DIGITECH/Desktop/MRI REPORT GENERATION/app/utils/logger.py) configures consistent, formatted stdout logs.

---

## 🔄 End-to-End Processing Workflow

```mermaid
graph TD
    A[MRI Image Upload] --> B(UploadService Validation)
    B --> C{Simulation Mode?}
    C -- Yes --> D[Generate Mock Findings]
    C -- No --> E[Ollama Vision API - MedGemma]
    E --> F[Raw Model Output String]
    D --> G[ExtractionService Parsing & Healing]
    F --> G
    G --> H[Pydantic Validation - MRIFindings]
    H --> I[Ollama Text API - Llama/Qwen]
    I --> J[Draft Radiology Report]
```

1.  **Upload Validation**: The file size and file type are checked against allowable constraints.
2.  **Visual Findings Generation**: The image is analyzed by the visual model (`MEDGEMMA_MODEL`), which is instructed to identify the anatomy, abnormal findings, lesion location, and severity.
3.  **Parsing & Normalization**: The raw LLM output is fed into `ExtractionService`, which cleans markdown backticks, parses JSON, performs healing (e.g. converting a comma-separated string to a proper list of findings), and loads the data into the Pydantic schema.
4.  **Clinical Drafting**: The structured findings are formatted into a medical drafting template and finalized by a clinical assistant LLM (`QWEN_MODEL`) to produce the final draft radiology report.
