FROM python:3.11.12
LABEL authors="Olivia Goodman"

WORKDIR /airportapp

ENV PYTHONDONTWRITEBYTECODE = 1
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENTRYPOINT ["python", "manage.py", "runserver", "0.0.0.0:8080"]
