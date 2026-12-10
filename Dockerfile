FROM python:3.11-slim

WORKDIR /app

# Installer les bibliothèques avant de copier le code
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py train.py api_test.py ./
COPY tests/ tests/
COPY data/ data/
COPY model/ model/
COPY templates/ templates/

EXPOSE 5000

# Gunicorn lance Flask sans le mode debug
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
