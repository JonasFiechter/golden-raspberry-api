#!/usr/bin/env bash
set -e

# Activate virtual environment
source "venv/bin/activate"

export $(grep -v '^#' .env | xargs)

# Run
flask --app main run -p 8000 --debug
