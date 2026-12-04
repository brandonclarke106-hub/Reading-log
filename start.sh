#!/bin/bash

# Collect static files (admin styling) so whitenoise can serve them
python manage.py collectstatic --no-input

# Run migrations
python manage.py migrate

# Start gunicorn
gunicorn reading_log.wsgi:application
