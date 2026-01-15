FROM python:3.11-slim

# Install Chromium and ChromeDriver
RUN apt-get update && apt-get install -y \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install --no-cache-dir selenium

# Copy the script
COPY buxfer_sync.py /usr/local/bin/buxfer_sync.py
RUN chmod +x /usr/local/bin/buxfer_sync.py

# Run the script
CMD ["python", "/usr/local/bin/buxfer_sync.py"]
