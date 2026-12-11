#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt && python manage.py migrate && python manage.py seed_full_c_syllabus && python manage.py seed_full_cpp_syllabus && python manage.py seed_full_dsa_syllabus && python manage.py collectstatic --noinput
