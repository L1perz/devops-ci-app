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

## CD lab

On push to protected main, `deploy` waits for `image`, then asks the
`devops-vm` runner to pass the published SHA to the local Ansible stand via
a restricted SSH command. The VM uses a root-owned reviewed playbook and
checks the requested SHA against main. The runner account has no sudo or
Docker group access. The workflow verifies health and version through Nginx.
