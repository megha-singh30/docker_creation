# 1. Start from a small official Python image
FROM python:3.11-slim

# 2. Set the working folder inside the container
WORKDIR /app

# 3. Copy the dependency list first (helps Docker cache this step)
COPY requirements.txt .

# 4. Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy your actual code into the container
COPY predict.py .

# 6. The command that runs when the container starts
CMD ["python", "predict.py"]
