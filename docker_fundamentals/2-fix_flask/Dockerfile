FROM python:3.12-slim

WORKDIR /app

EXPOSE 5000

COPY . .
RUN python -m pip install -r requirements.txt

CMD ["python", "app.py"]
