FROM python:3.12-slim

WORKDIR /dashboard

RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose the port Dash will run on
EXPOSE 8050

# Environment variables (optional but common)
ENV PYTHONUNBUFFERED=1

# Default command to run the Dash app
# Adjust this line to match how you start your dash app.
# For example, if you run `python -m app.main` locally, use that.
CMD ["python", "-m", "app"]
