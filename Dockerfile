# Dockerfile for the Garden Advice console app

# Start from a small official Python image
FROM python:3.12-slim

# Work inside the /app folder in the container
WORKDIR /app

# Copy the program into the container
COPY garden_advice.py .

# Run the program when the container starts
CMD ["python", "garden_advice.py"]
