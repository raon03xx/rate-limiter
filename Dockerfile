# Base image
FROM python:3.12-slim

# working directory
WORKDIR /app

# Copy requirements.txt
COPY requirements.txt .

# install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all files from application folder
COPY . .

# port
EXPOSE 8080

# RUN
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]


