FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install flask
RUN python3 db.py
CMD ["python3", "app.py"]