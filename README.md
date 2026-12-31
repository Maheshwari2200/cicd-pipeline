# Automated CI/CD Pipeline

A Flask service that is linted, tested, containerised, published and deployed automatically with GitHub Actions.

```
push to main -> lint + test -> build image -> smoke test -> push to GHCR -> deploy
pull request -> lint + test -> build image -> smoke test
```

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
python -m app.main               # http://localhost:8000
```

With Docker:
```bash
docker build -t cicd-pipeline .
docker run -p 8000:8000 cicd-pipeline
```

## Set up on GitHub
1. Create an empty repository named `cicd-pipeline`.
2. In this folder:
   ```bash
   git init -b main
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/<username>/cicd-pipeline.git
   git push -u origin main
   ```
3. Open the **Actions** tab to watch the run.

## Deployment (optional)
The image is published to GitHub Container Registry. To deploy it, create an image-based web service on a host such as Render, pointing to `ghcr.io/<username>/cicd-pipeline:latest` (make the package public or give the host registry credentials). Copy the service's deploy hook URL into a repository secret named `DEPLOY_HOOK_URL`. Without it, the deploy step is skipped.

## DevOps concepts shown
- Continuous integration: linting, tests and a coverage gate on every push and pull request
- Containerisation: slim image, non-root user, health check
- Continuous delivery: images tagged by commit SHA, so any version can be rolled back to
- Secrets management: no credentials stored in the code
