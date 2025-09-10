FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY generate_files.py .
RUN python generate_files.py
COPY app.py .
WORKDIR /app/html_files
EXPOSE 8000
CMD ["python", "-m", "http.server", "8000"]