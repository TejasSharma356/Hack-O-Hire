# SOC-AI: Autonomous Cyber Incident Response System

## Overview
An offline SOC engine built with Python, capable of ingesting logs, detecting anomalies using ML (PyOD), correlating incidents, and generating response playbooks.

## Project Structure
- `src/ingestion`: Log parsing and normalization (Team 1)
- `src/features`: User/Entity Behavior Analytics (UEBA) feature extraction (Team 2)
- `src/detection`: Anomaly detection using isolation forests/LOF (Team 3)
- `src/correlation`: Rule-based incident correlation engine (Team 4)
- `src/response`: API, Dashboard, and LLM-based response generation (Team 5)
- `src/shared`: Common data schemas and interfaces

## Setup
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python src/main.py
   ```

## Development
- **Main Branch**: `main` (Production ready)
- **Dev Branch**: `dev` (Integration)
- **Feature Branches**: `feature/<team-name>-<feature>`

## Configuration
- Copy `.env.example` to `.env` (if applicable) and set environment variables.
- Adjust settings in `src/config/settings.py`.
