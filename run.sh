#!/usr/bin/env bash
# Ejecuta la API con recarga automática
# Uso: ./run.sh
uvicorn main:app --reload --host 0.0.0.0 --port 8000