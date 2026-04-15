# Use a stable fixed version of Python/Debian
FROM python:3.11-slim-bookworm

# Install OpenJDK-17 for PySpark (Stable version for Bookworm)
RUN apt-get update && \
    apt-get install -y openjdk-17-jre-headless ant && \
    apt-get clean;

# Set JAVA_HOME
ENV JAVA_HOME /usr/lib/jvm/java-17-openjdk-amd64/
RUN export JAVA_HOME

# Set the working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Default command (will be overridden in docker-compose for different services)
CMD ["python", "producer/traffic_producer.py"]
