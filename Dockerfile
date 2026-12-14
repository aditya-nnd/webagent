FROM mcr.microsoft.com/playwright/python:v1.52.0-noble
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && mkdir -p /app/data && chown -R pwuser:pwuser /app
COPY --chown=pwuser:pwuser agent.py health.py ./
USER pwuser
ENV PYTHONUNBUFFERED=1 PORT=10000
EXPOSE 10000
CMD ["python","-u","agent.py","run"]
