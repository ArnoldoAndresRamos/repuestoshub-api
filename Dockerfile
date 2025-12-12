FROM python:3.11-slim 

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app 

# Instala Gunicorn y las dependencias de RepuestosHub
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo el proyecto
COPY . .

# Comando de inicio: Asegúrate que 'core.wsgi:application' sea correcto
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "core.wsgi:application"]
