FROM python:3.12-slim
RUN useradd --create-home runner
WORKDIR /app
COPY application.py index.html ./
USER runner
EXPOSE 8000
CMD ["python", "-u", "application.py"]
