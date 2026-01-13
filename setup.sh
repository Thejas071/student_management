#!/bin/bash

echo "========================================"
echo "Student Management System - Setup"
echo "========================================"
echo ""

echo "[1/5] Installing Django..."
pip install django
echo ""

echo "[2/5] Creating database migrations..."
python manage.py makemigrations
echo ""

echo "[3/5] Applying migrations..."
python manage.py migrate
echo ""

echo "[4/5] Setup complete!"
echo ""

echo "========================================"
echo "Next Steps:"
echo "========================================"
echo "1. Create a superuser (admin):"
echo "   python manage.py createsuperuser"
echo ""
echo "2. Run the server:"
echo "   python manage.py runserver"
echo ""
echo "3. Open your browser:"
echo "   http://127.0.0.1:8000/"
echo "========================================"
echo ""
