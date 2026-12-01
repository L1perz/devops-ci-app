# devops-ci-app
Учебное Flask-приложение для практической работы № 10.
CI: Pylint → pytest → Docker build → smoke-test → GHCR.
Публикация образа выполняется только из `main`. В Pull Request выполняются проверки без push.
- health endpoint: `/health`;
- образ: `ghcr.io/l1perz/devops-ci-app`;
- основной workflow: `.github/workflows/ci.yml`.

## Local checks

```sh
python -m pip install -r app/requirements.txt -r requirements-dev.txt
python -m pylint app --score=no
python -m pytest -q
docker build -t devops-ci-app:local .
```

The container smoke test verifies the real Gunicorn entry point and the /health response.
