# Predictive Maintenance Dashboard

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7.2-F7931E?logo=scikit-learn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-python%3A3.11--slim-2496ED?logo=docker&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?logo=powerbi&logoColor=black)

**Category:** Machine Learning / Data Analytics / Dashboard

An end-to-end predictive maintenance prototype that simulates industrial machine telemetry, validates incoming sensor readings, predicts machine failure probability using a trained scikit-learn Random Forest pipeline, triggers JSON webhook alerts at a 70% risk threshold, logs predictions to CSV, and visualizes machine health in a Power BI Desktop dashboard.

> **Repository Context:** This project originates from an existing GitHub repository that I downloaded to study, document, understand, and incrementally improve as part of my learning journey in Machine Learning, Data Analytics, and Software Engineering. See [Author and Original Project Credits](#author-and-original-project-credits) and [My Contributions](#my-contributions) for full transparency.

---

## Table of Contents

1. [About Me / Developer](#about-me--developer)
2. [Project Overview](#project-overview)
3. [Project Development Journey](#project-development-journey)
4. [My Contributions](#my-contributions)
5. [What I Learned](#what-i-learned)
6. [Problem Statement](#problem-statement)
7. [Project Objectives](#project-objectives)
8. [Key Features](#key-features)
9. [Technology Stack](#technology-stack)
10. [How the Project Works](#how-the-project-works)
11. [System Architecture and Workflow](#system-architecture-and-workflow)
12. [Project Folder Structure](#project-folder-structure)
13. [Installation and Setup](#installation-and-setup)
14. [How to Run the Application](#how-to-run-the-application)
15. [Dataset Information](#dataset-information)
16. [Machine Learning Model Information](#machine-learning-model-information)
17. [Model Evaluation Results](#model-evaluation-results)
18. [Dashboard and Visuals](#dashboard-and-visuals)
19. [Future Improvements](#future-improvements)
20. [Limitations](#limitations)
21. [Author and Original Project Credits](#author-and-original-project-credits)
22. [License](#license)
23. [Contact](#contact)

---

## About Me / Developer

- **Name:** Abhishek Sharma
- **Status:** Student and Aspiring Software Developer
- **GitHub:** [@itsprincecode](https://github.com/itsprincecode)

I am exploring practical, end-to-end applications across Python backend workflows, machine learning pipelines, data quality engineering, containerization, and BI dashboards. This repository serves as a hands-on study and adaptation project where I analyze how an ML classifier moves from an exploratory Jupyter notebook into a containerized monitoring loop and Power BI reporting layer.

---

## Project Overview

The codebase implements a containerized Python monitoring pipeline paired with an offline model-training notebook and a Power BI Desktop report:

- **Simulation & Validation**: Generates synthetic sensor readings every 2 seconds (`src/data_simulator.py`) and enforces schema, type, finiteness, and physical range rules (`src/data_quality.py`).
- **ML Inference & Alerting**: Scores validated readings with a serialized `RandomForestClassifier` pipeline (`models/random_forest.pkl`), classifies status as `NORMAL` or `HIGH RISK` (`>= 0.70`), and posts JSON alerts via `WEBHOOK_URL` (`src/webhook_alert.py`).
- **Logging, Drift Checks & BI**: Persists valid predictions to `logs/sensor_logs.csv`, isolates invalid records in `logs/data_quality_errors.csv`, supports an on-demand 3-sigma drift check (`src/drift_detection.py`), and powers the Power BI Desktop report (`Predictive Performance.pbix`).

---

## Project Development Journey

This repository is currently in the **study and architectural analysis** stage:

1. **Codebase Inspection (Completed)**: Reviewed every Python module, the Jupyter notebook, Dockerfile, deployment runbook, CSV schemas, serialized model pipeline, and Power BI report layout to map the true end-to-end execution flow.
2. **Technical Documentation (Completed)**: Authored this structured portfolio `README.md` accurately reflecting implemented behavior, verified notebook metrics, and known limitations.
3. **Hands-On Adaptation & Improvements (Upcoming / In Progress)**: Planning targeted enhancements such as making notebook paths portable, adding automated unit tests, integrating live drift checks, and improving dashboard interactivity—without misrepresenting planned tasks as finished work.

---

## My Contributions

To keep attribution accurate and transparent:

- **Verified Contributions So Far:**
  - Inspected and verified the full codebase, ML pipeline configuration, CSV log schemas, and Power BI report structure.
  - Authored this comprehensive, portfolio-ready `README.md` with verified evaluation metrics, system architecture diagram, setup instructions, and documented limitations.
- **Original Implementation (Unmodified):**
  - All existing source scripts (`src/*.py`), training notebook (`notebooks/predictive_performance.ipynb`), saved model (`models/random_forest.pkl`), dataset (`data.csv`), Power BI file (`Predictive Performance.pbix`), `Dockerfile`, and `DEPLOYMENT.md` are from the original downloaded repository.
- **Future Contributions (Placeholder — Not Yet Implemented):**
  - *[Placeholder: List code commits, bug fixes, test suites, model experiments, or dashboard updates here as they are implemented and verified.]*

---

## What I Learned

Studying this codebase provides practical exposure to the following concepts and tools (listed as learning areas explored through the project):

- **Machine Learning Pipelines & Imbalanced Classification**:
  - Using `train_test_split(..., stratify=y)` to preserve class ratios on an imbalanced dataset (`3.39%` failure rate).
  - Combining `ColumnTransformer`, `OneHotEncoder(handle_unknown="ignore")`, and `RandomForestClassifier(class_weight="balanced")` inside a single `sklearn.pipeline.Pipeline` so preprocessing and inference stay coupled.
  - Interpreting Precision, Recall, F1-score, ROC-AUC, confusion matrices, and feature importances beyond raw accuracy.
- **Data Engineering & Defensive Validation**:
  - Designing a validation gate (`src/data_quality.py`) that checks missing fields, categorical membership, numeric parsing, `math.isfinite`, and range bounds before inference.
  - Separating valid telemetry logs (`logs/sensor_logs.csv`) from rejected payloads (`logs/data_quality_errors.csv`).
- **Operational Python & Alerting**:
  - Structuring modular scripts for simulation, validation, monitoring, drift checking, and webhook delivery using Python standard library modules (`csv`, `pathlib`, `urllib.request`, `json`, `os`).
  - Applying a simple 3-sigma statistical baseline check (`src/drift_detection.py`) against historical training data.
- **Containerization & BI Integration**:
  - Packaging a Python ML worker in `Dockerfile` (`python:3.11-slim`) with unbuffered logs (`python -u`) and persistent host volume mounts (`-v .../logs:/app/logs`).
  - Connecting logged CSV predictions to Power BI Desktop visuals (`Predictive Performance.pbix`) backed by `DAX Measures`.

---

## Problem Statement

Unplanned industrial equipment failures disrupt production schedules and increase maintenance costs. A practical predictive maintenance workflow requires more than fitting a classifier on historical data: incoming sensor streams must be validated against expected bounds, predictions must be logged consistently for operational visibility, threshold-based alerts must notify operators when risk rises, and incoming distributions must be checked for drift relative to training baselines.

---

## Project Objectives

- Inspect historical machine telemetry (`data.csv`) and train a binary failure-prediction pipeline (`notebooks/predictive_performance.ipynb`).
- Simulate a continuous 2-second sensor stream matching the model's input schema (`src/data_simulator.py`).
- Enforce pre-inference data quality validation and log rejected readings (`src/data_quality.py`).
- Score readings in real time, assign `NORMAL` / `HIGH RISK` status, and store prediction logs (`src/real_time_monitor.py`).
- Send HTTP `POST` webhook notifications when predicted failure probability reaches `>= 0.70` (`src/webhook_alert.py`).
- Provide statistical drift diagnostics (`src/drift_detection.py`), Docker deployment (`Dockerfile`), and a Power BI dashboard (`Predictive Performance.pbix`).

---

## Key Features

### Implemented in the Original Codebase

- **EDA & Model Training Notebook** (`notebooks/predictive_performance.ipynb`): Dataset verification, failure-rate analysis by machine `Type` and failure mode (`HDF`, `OSF`, `PWF`, `TWF`, `RNF`), stratified split, Random Forest training, evaluation metrics, confusion matrix, and feature importance plot.
- **Sensor Stream Simulator** (`src/data_simulator.py`): Generates timestamped readings every 2 seconds for `Type`, `Air temperature [K]`, `Process temperature [K]`, `Rotational speed [rpm]`, `Torque [Nm]`, and `Tool wear [min]`.
- **Data Quality Validation** (`src/data_quality.py`): Rejects missing fields, invalid machine types (outside `L`, `M`, `H`), non-finite numbers, and out-of-range measurements, logging rejections to `logs/data_quality_errors.csv`.
- **Real-Time Inference Loop** (`src/real_time_monitor.py`): Loads `models/random_forest.pkl` via `joblib`, predicts failure probability with `predict_proba`, classifies `HIGH RISK` (`>= 0.7`) vs. `NORMAL`, and appends records to `logs/sensor_logs.csv`.
- **Webhook Alerting** (`src/webhook_alert.py`): Sends a JSON `POST` payload (10-second timeout) to the `WEBHOOK_URL` environment variable when `HIGH RISK` occurs.
- **Standalone Drift Detection** (`src/drift_detection.py`): Compares the mean of the latest 5 rows in `logs/sensor_logs.csv` against `data.csv` mean +/- 3 standard deviations across the 5 numerical sensor columns.
- **Power BI Dashboard** (`Predictive Performance.pbix`): Visualizes `sensor_logs` via 4 KPI cards, a probability trend line chart, a torque-vs-speed scatter chart, a machine status donut chart, and a live telemetry table.
- **Docker Containerization** (`Dockerfile`, `DEPLOYMENT.md`): Packages `src/` and `models/` on `python:3.11-slim` with a Windows + Docker Desktop deployment runbook.

### Planned / Not Yet Implemented

- Live industrial telemetry ingestion (e.g., MQTT, OPC-UA, or REST ingestion API) replacing random simulation.
- Automated drift checks inside `src/real_time_monitor.py` rather than manual CLI execution.
- Automated Power BI refresh / streaming push without manual reload.
- Automated unit and integration tests (e.g., `pytest`) alongside the existing standalone check scripts (`src/data_quality.py`, `src/test_alert.py`).

---

## Technology Stack

| Layer / Category | Technology | Purpose in This Repository |
|---|---|---|
| Language | Python (`3.11+` runtime; `3.10.3` in notebook metadata) | Monitoring worker, simulation, validation, drift detection, and webhook alerting |
| Data Processing | `pandas` (`numpy` in notebook) | CSV loading, baseline statistics, and single-row inference DataFrames |
| Machine Learning | `scikit-learn==1.7.2` | `ColumnTransformer`, `OneHotEncoder`, `Pipeline`, `RandomForestClassifier`, evaluation metrics |
| Model Persistence | `joblib` | Loading serialized pipeline `models/random_forest.pkl` |
| Notebook Plotting | `matplotlib`, `seaborn` | Confusion matrix and feature importance visualizations |
| Alerting | Python `urllib.request`, `json`, `os` | Outbound JSON `POST` webhook notifications to `WEBHOOK_URL` |
| BI Dashboard | Power BI Desktop (`Predictive Performance.pbix`) | Interactive KPI cards, trend line, scatter plot, status donut chart, and telemetry table |
| Containerization | Docker (`python:3.11-slim`) | Portable execution of `src/real_time_monitor.py` with mounted log storage |

---

## How the Project Works

1. **Offline Training (`notebooks/predictive_performance.ipynb`)**:
   `data.csv` (10,000 rows) is split 80/20 stratified on `Machine failure`. A scikit-learn `Pipeline` one-hot encodes `Type` (`L`, `M`, `H`), passes the 5 numerical sensor features through unchanged, and trains a balanced `RandomForestClassifier`. The trained pipeline is stored at `models/random_forest.pkl`.
2. **Real-Time Monitoring Loop (`src/real_time_monitor.py`)**:
   On startup, the script loads `models/random_forest.pkl` and creates `logs/sensor_logs.csv` and `logs/data_quality_errors.csv` with headers if absent. Every 2 seconds:
   - `generate_sensor_reading()` creates a simulated reading with an ISO timestamp.
   - `validate_sensor_data()` validates schema, type, finiteness, and numeric bounds.
   - Invalid readings are appended to `logs/data_quality_errors.csv` and skipped.
   - Valid readings are passed as a `pandas.DataFrame` to `model.predict_proba(input_data)[0][1]`.
   - Probabilities `>= 0.7` are labeled `HIGH RISK` (otherwise `NORMAL`) and appended to `logs/sensor_logs.csv`.
   - When `HIGH RISK` is triggered, `send_alert()` posts a JSON payload to `WEBHOOK_URL` (or prints an error notice if `WEBHOOK_URL` is unset).
3. **Drift Diagnostics & BI Reporting**:
   - Running `src/drift_detection.py` compares the latest 5 rows in `logs/sensor_logs.csv` against `data.csv` baselines.
   - Opening `Predictive Performance.pbix` in Power BI Desktop and refreshing `sensor_logs` updates the dashboard visuals from `logs/sensor_logs.csv`.

---

## System Architecture and Workflow

```mermaid
flowchart TD
    A["Historical Dataset (data.csv)"] -->|Train & Evaluate| B["ML Pipeline (notebooks/predictive_performance.ipynb)"]
    B -->|Serialized Model| C["models/random_forest.pkl"]

    D["Sensor Simulator (src/data_simulator.py)"] -->|Reading every 2s| E["Data Quality Validator (src/data_quality.py)"]
    E -->|Invalid| F["logs/data_quality_errors.csv"]
    E -->|Valid| G["Real-Time Monitor (src/real_time_monitor.py)"]
    C --> G

    G -->|Log Prediction| H["logs/sensor_logs.csv"]
    G -->|"probability >= 0.70"| I["Webhook Alerter (src/webhook_alert.py)"]
    I -->|HTTP POST JSON| J["External Webhook (WEBHOOK_URL)"]

    A -->|Baseline Mean & Std| K["Drift Detector (src/drift_detection.py)"]
    H -->|Latest 5 Readings| K

    H -->|Manual Refresh| L["Power BI Dashboard (Predictive Performance.pbix)"]
```

---

## Project Folder Structure

```text
Predictive-Maintenance-main/
├── .gitignore                          # Ignores .env, virtualenvs, __pycache__, *.pyc, checkpoints
├── DEPLOYMENT.md                       # Windows + Docker Desktop deployment and troubleshooting runbook
├── Dockerfile                          # python:3.11-slim image running src/real_time_monitor.py
├── Predictive Performance.pbix         # Power BI Desktop dashboard for sensor_logs monitoring
├── README.md                           # Project documentation
├── data.csv                            # 10,000-row machine telemetry and failure dataset
├── requirements.txt                    # Runtime dependencies (pandas, joblib, scikit-learn==1.7.2)
├── logs/
│   ├── data_quality_errors.csv         # Rejected sensor readings with timestamps and error messages
│   └── sensor_logs.csv                 # Validated readings with failure_probability and machine_status
├── models/
│   └── random_forest.pkl               # Serialized scikit-learn preprocessing + RandomForestClassifier pipeline
├── notebooks/
│   └── predictive_performance.ipynb    # EDA, preprocessing, model training, evaluation, and feature importance
└── src/
    ├── data_quality.py                 # Schema, type, finiteness, and range validation + built-in CLI test
    ├── data_simulator.py               # Simulated sensor reading generator (2-second interval)
    ├── drift_detection.py              # Offline 3-sigma drift check comparing logs vs. data.csv
    ├── real_time_monitor.py            # Main monitoring loop orchestrating simulation, scoring, logging, alerts
    ├── test_alert.py                   # Standalone CLI test for the 0.70 risk threshold logic
    └── webhook_alert.py                # HTTP POST JSON webhook dispatcher using WEBHOOK_URL env var
```

---

## Installation and Setup

### Prerequisites

- **Python 3.11+** (matches `Dockerfile`; `scikit-learn==1.7.2` is pinned in `requirements.txt` to match `models/random_forest.pkl`)
- **Docker Desktop** (optional, for containerized execution; `DEPLOYMENT.md` lists WSL 2 on Windows)
- **Power BI Desktop** (optional, on Windows, to open and refresh `Predictive Performance.pbix`)

### Local Python Setup

1. Navigate to the project root directory:

   ```bash
   cd Predictive-Maintenance-main
   ```

2. Create and activate a virtual environment:

   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. Install runtime dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   > **Note:** `notebooks/predictive_performance.ipynb` additionally imports `numpy`, `matplotlib`, and `seaborn`. Install `jupyter`, `numpy`, `matplotlib`, and `seaborn` if you plan to re-run the notebook locally.

4. *(Optional)* Set `WEBHOOK_URL` if you want `HIGH RISK` events posted to an HTTP webhook endpoint:

   - **Windows (PowerShell):**
     ```powershell
     $env:WEBHOOK_URL = "https://your-webhook-endpoint.example.com"
     ```
   - **Linux / macOS:**
     ```bash
     export WEBHOOK_URL="https://your-webhook-endpoint.example.com"
     ```

---

## How to Run the Application

### Option 1: Run Locally with Python

Invoke `src/real_time_monitor.py` directly from the project root (its sibling imports rely on `src/` being added to `sys.path`):

```bash
python -u src/real_time_monitor.py
```

Stop monitoring at any time with `Ctrl + C`.

#### Auxiliary and Diagnostic Scripts

```bash
# Run built-in data quality validation test cases (valid, missing, invalid)
python src/data_quality.py

# Run threshold classification test cases (0.15 to 0.95 against 0.70 threshold)
python src/test_alert.py

# Run standalone sensor simulator (prints simulated readings every 2 seconds)
python src/data_simulator.py

# Check for sensor drift against data.csv (requires at least 5 rows in logs/sensor_logs.csv)
python src/drift_detection.py
```

### Option 2: Run with Docker

1. Build the Docker image from the project root:

   ```bash
   docker build -t predictive-maintenance .
   ```

2. Run the container with `logs/` mounted to persist CSV logs on the host:

   - **Windows (CMD):**
     ```cmd
     docker run --name predictive-monitor -v "%cd%\logs:/app/logs" predictive-maintenance
     ```
   - **Windows (PowerShell):**
     ```powershell
     docker run --name predictive-monitor -v "${PWD}\logs:/app/logs" predictive-maintenance
     ```
   - **Linux / macOS:**
     ```bash
     docker run --name predictive-monitor -v "$(pwd)/logs:/app/logs" predictive-maintenance
     ```

   Pass `-e WEBHOOK_URL="..."` if you want webhook notifications delivered from inside the container. See [DEPLOYMENT.md](DEPLOYMENT.md) for the complete Windows runbook and troubleshooting guide.

### Option 3: Open the Power BI Dashboard

1. Run `src/real_time_monitor.py` (locally or in Docker) to populate `logs/sensor_logs.csv`.
2. Open `Predictive Performance.pbix` in **Power BI Desktop**.
3. Update or refresh the `sensor_logs` data source path to point to your local `logs/sensor_logs.csv`.

---

## Dataset Information

- **File**: `data.csv`
- **Size**: `10,000` rows, `14` columns, `0` missing values, `0` duplicate rows (verified in `notebooks/predictive_performance.ipynb`).
- **Source Attribution**: External dataset origin/citation is not documented inside the repository files (**needs confirmation** from the original author).

### Columns and Summary Statistics (Verified from `data.csv` & Notebook Outputs)

| Column | Data Type | Range / Values | Notes |
|---|---|---|---|
| `UDI` | `int64` | `1` – `10000` | Unique identifier (excluded from model features) |
| `Product ID` | `object` | 10,000 unique IDs | Product identifier (excluded from model features) |
| `Type` | `object` | `L` (6,000), `M` (2,997), `H` (1,003) | Machine quality variant (categorical feature) |
| `Air temperature [K]` | `float64` | `295.3` – `304.5` (mean `300.00`) | Model input feature |
| `Process temperature [K]` | `float64` | `305.7` – `313.8` (mean `310.01`) | Model input feature |
| `Rotational speed [rpm]` | `int64` | `1168` – `2886` (mean `1538.78`) | Model input feature |
| `Torque [Nm]` | `float64` | `3.8` – `76.6` (mean `39.99`) | Model input feature |
| `Tool wear [min]` | `int64` | `0` – `253` (mean `107.95`) | Model input feature |
| `Machine failure` | `int64` | `0` (9,661), `1` (339; `3.39%`) | Binary target variable (`y`) |
| `TWF`, `HDF`, `PWF`, `OSF`, `RNF` | `int64` | Binary (`0` / `1`) | Failure indicator counts: `HDF` (115), `OSF` (98), `PWF` (95), `TWF` (46), `RNF` (19) |

### Failure Rate by Machine `Type`

| Type | Total Records | Failures | Failure Rate |
|---|---|---|---|
| `L` | 6,000 | 235 | 3.92% |
| `M` | 2,997 | 83 | 2.77% |
| `H` | 1,003 | 21 | 2.09% |

### Data Quality Validation Bounds (`src/data_quality.py`)

| Field | Validation Rule |
|---|---|
| `Type` | Must be `"L"`, `"M"`, or `"H"` |
| `Air temperature [K]` | Finite float in `[295, 305]` |
| `Process temperature [K]` | Finite float in `[305, 315]` |
| `Rotational speed [rpm]` | Finite float in `[1000, 3000]` |
| `Torque [Nm]` | Finite float in `[0, 80]` |
| `Tool wear [min]` | Finite float in `[0, 250]` |

---

## Machine Learning Model Information

The serialized pipeline `models/random_forest.pkl` (saved under `scikit-learn==1.7.2`) corresponds to the `model_pipeline` built in `notebooks/predictive_performance.ipynb`:

- **Train/Test Split**: `train_test_split(..., test_size=0.20, random_state=42, stratify=y)`
  - Training set: `8,000` samples (`7,729` normal, `271` failure)
  - Test set: `2,000` samples (`1,932` normal, `68` failure)
- **Preprocessing (`ColumnTransformer`)**:
  - `categorical`: `OneHotEncoder(handle_unknown="ignore")` on `["Type"]`
  - `numerical`: `"passthrough"` on `["Air temperature [K]", "Process temperature [K]", "Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"]`
- **Classifier (`RandomForestClassifier`)**:
  - `n_estimators=200`, `max_depth=12`, `min_samples_split=5`, `class_weight="balanced"`, `random_state=42`, `n_jobs=-1`
- **Inference & Alert Decision Rule (`src/real_time_monitor.py`)**:
  - Uses `model.predict_proba(input_data)[0][1]` and classifies `HIGH RISK` at `>= 0.70` (else `NORMAL`).

---

## Model Evaluation Results

The metrics below are directly verified from saved outputs in `notebooks/predictive_performance.ipynb` on the 2,000-sample stratified test set (`y_pred` uses scikit-learn's default `0.50` threshold; `roc_auc_score` evaluates `y_prob`):

| Metric | Value |
|---|---|
| Accuracy | `0.9790` (`97.9%`) |
| Precision (Class `1` - Failure) | `0.7321` |
| Recall (Class `1` - Failure) | `0.6029` |
| F1 Score (Class `1` - Failure) | `0.6613` |
| ROC-AUC | `0.9705` |

### Classification Report & Confusion Matrix (`n = 2,000`)

| Class | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| `0` (Normal) | `0.99` | `0.99` | `0.99` | `1,932` |
| `1` (Failure) | `0.73` | `0.60` | `0.66` | `68` |

```text
Confusion Matrix:
[[1917,   15],   # True Negatives: 1917 | False Positives: 15
 [  27,   41]]   # False Negatives: 27 | True Positives: 41
```

### Feature Importances

| Encoded Feature | Importance |
|---|---|
| `numerical__Rotational speed [rpm]` | `0.306431` |
| `numerical__Torque [Nm]` | `0.296601` |
| `numerical__Tool wear [min]` | `0.206096` |
| `numerical__Air temperature [K]` | `0.100122` |
| `numerical__Process temperature [K]` | `0.070537` |
| `categorical__Type_L` | `0.010123` |
| `categorical__Type_M` | `0.006089` |
| `categorical__Type_H` | `0.004001` |

---

## Dashboard and Visuals

`Predictive Performance.pbix` contains a single report page (`Predictive Maintaince`, `1280x720`) connected to `sensor_logs` and a `DAX Measures` table:

- **KPI Cards (4)**: `Total Readings`, `Average Failure Risk`, `High Risk Alerts`, `Normal Readings`
- **Failure Probability Trend (`lineChart`)**: Average `failure_probability` over `timestamp`
- **Sensor Condition Analysis (`scatterChart`)**: Average `Torque [Nm]` vs. average `Rotational speed [rpm]`, sized by average `Tool wear [min]` and grouped by `machine_status`
- **Machine Status Distribution (`donutChart`)**: Record counts by `machine_status`
- **Live Machine Monitoring (`tableEx`)**: Detailed log rows (`timestamp`, `failure_probability`, `machine_status`, `Rotational speed [rpm]`, `Torque [Nm]`)

### Screenshots

No standalone screenshot files are present in the repository yet. Placeholders for future captures:

- `[Placeholder: Power BI Predictive Maintenance Dashboard Screenshot]`
- `[Placeholder: Real-Time Console Monitoring & Webhook Alert Output Screenshot]`
- `[Placeholder: Confusion Matrix & Feature Importance Plots from Notebook]`

---

## Future Improvements

Planned improvements grounded in the current codebase:

- **Portable Notebook Paths & Model Export**: Replace hardcoded Windows paths (`C:/Users/HP/OneDrive/Desktop/Predictive-Maintenance...`) in `notebooks/predictive_performance.ipynb` with relative `pathlib` paths and add an explicit `joblib.dump` export step.
- **Automated Drift Integration**: Integrate `src/drift_detection.py` directly into `src/real_time_monitor.py` (with sliding-window checks and `data.csv` included in the Docker image if needed).
- **Automated Testing**: Add a `pytest` suite covering `validate_sensor_data`, threshold classification, prediction output shapes, and mocked `send_alert` calls.
- **Realistic Failure-Scenario Simulation & Threshold Calibration**: Enhance `src/data_simulator.py` with optional anomaly/degradation scenarios so `HIGH RISK` alerts can be demonstrated end-to-end, and evaluate `0.50` vs. `0.70` alert thresholds.
- **Live Telemetry & Auto-Refreshing Dashboard**: Explore connecting real/streaming telemetry (e.g., MQTT or FastAPI) and adding an auto-refreshing web UI alongside `Predictive Performance.pbix`.

---

## Limitations

- **Simulated Sensor Data**: `src/data_simulator.py` uses uniform random sampling rather than physical machine sensors or correlated degradation curves; all 29 sample rows currently in `logs/sensor_logs.csv` are classified as `NORMAL`.
- **Instantaneous Failure Prediction**: As noted in `DEPLOYMENT.md`, the model predicts the dataset's binary `Machine failure` label for the current reading rather than validated future-horizon forecasting (such as 24-hour-ahead Remaining Useful Life).
- **Manual Power BI Refresh**: `Predictive Performance.pbix` requires manual CSV refresh in Power BI Desktop.
- **Standalone Drift Check**: `src/drift_detection.py` is run manually, inspects only the latest 5 rows against a 3-sigma mean threshold, and cannot run inside the default Docker container because `Dockerfile` does not copy `data.csv`.
- **scikit-learn Version Pinning**: `models/random_forest.pkl` was serialized with `scikit-learn==1.7.2`; running under newer versions (e.g., `1.9.1`) produces `InconsistentVersionWarning`.
- **Threshold Mismatch Between Evaluation & Runtime**: Notebook evaluation metrics reflect the default `0.50` classification threshold, whereas `src/real_time_monitor.py` alerts at `>= 0.70`.

---

## Author and Original Project Credits

- **Original Implementation**: Created by the original repository author and downloaded from a friend's GitHub repository (`Predictive-Maintenance-main`).
  - **Original Author Name & Repository URL**: *Needs confirmation* — no author name, email, `.git` commit history, or upstream URL is included in the downloaded archive. Please add the original creator's name and repository link here to ensure proper credit.
- **Study, Analysis & Documentation**: [Prince Maurya](https://github.com/itsprincecode) — full codebase verification and portfolio documentation (`README.md`).

---

## License

*License information needs confirmation.* No `LICENSE` file, copyright notice, or license header exists in the downloaded repository files. Before redistributing, modifying publicly, or adopting a license for this repository, please verify the original repository's licensing terms with the original author and add the appropriate `LICENSE` file.

---

## Contact

- **Developer:** Prince Maurya
- **GitHub Profile:** [https://github.com/itsprincecode](https://github.com/itsprincecode)
- *(Add preferred contact channels or GitHub Discussions/Issues link here if desired.)*
