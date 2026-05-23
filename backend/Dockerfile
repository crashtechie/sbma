FROM python:3.13-slim

#install astral UV and dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir astral uv


# Set working directory and copy project files
WORKDIR /app
COPY . /app

# Expose the port that the application will run on and port for connecting to the database and a seperate for react frontend
EXPOSE 8000
EXPOSE 5432
EXPOSE 3000

# Set directory for user to work in
WORKDIR /app

# Command to run the application
CMD ["uv", "run", "django", "runserver", "0.0.0.0:8000"]