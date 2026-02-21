# Use a newer Python version to avoid base image vulnerabilities
FROM python:3.9-slim

WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Upgrade pip, setuptools, and wheel first to ensure base image versions are replaced
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# Install dependencies with fixed versions
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Expose port
EXPOSE 8080

# Run the application
CMD ["python", "app.py"]