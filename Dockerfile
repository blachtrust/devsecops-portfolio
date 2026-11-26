FROM  python:3.13-slim
WORKDIR  /app
RUN  useradd --create-home --uid 10001 appuser
COPY --chown=appuser:appuser app.py /app/app.py
USER appuser
ENV APP_HOST=0.0.0.0
EXPOSE 8000
CMD ["python", "-B", "app.py"]
