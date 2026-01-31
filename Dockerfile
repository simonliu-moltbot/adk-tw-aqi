FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose default ADK Web port
EXPOSE 8000

# Run ADK Web
CMD ["adk", "web", ".", "--port", "8000", "--host", "0.0.0.0"]
