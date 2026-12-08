#!/usr/bin/env bash
# Script de build para Render: se ejecuta en cada deploy
set -o errexit

pip install -r src/requirements.txt
python src/manage.py collectstatic --noinput
python src/manage.py migrate
