
FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml .
RUN python - <<'PY'
reqs=['fastapi','uvicorn','jinja2','pydantic<3','requests','python-multipart','beautifulsoup4','bleach','redis','rq']
import subprocess
subprocess.check_call(['pip','install','--no-cache-dir',*reqs])
PY
COPY app app
EXPOSE 8080
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8080"]
