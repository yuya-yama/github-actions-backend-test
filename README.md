# github-actions-backend-test

A minimal Python API for learning GitHub Actions CI/CD.

## Run locally

Requires uv. Sync dependencies using Python 3.12:

```bash
uv sync --python 3.12
```

Dependencies are resolved through the package index configured in
`pyproject.toml`. Commit `uv.lock` to keep dependency versions reproducible.

Start the API:

```bash
uv run --locked uvicorn main:app --host 127.0.0.1 --port 8000
```

In another terminal:

```bash
curl -i http://127.0.0.1:8000/hello
```

Expected: HTTP 200 with `{"message":"Hello, GitHub Actions!"}`.
The server also prints `Hello API was called`.

Stop the server with Ctrl+C.

## Run checks

Install dependencies, including the development tools, with `uv sync --locked`.
Run the API test, lint, and formatting checks:

```bash
uv run --locked python -m unittest discover -s tests -v
uv run --locked ruff check .
uv run --locked ruff format --check .
```

The test uses FastAPI's TestClient; no running server is required.
To apply formatting changes, run `uv run --locked ruff format .`.

## Run with Docker

Requires a running Docker engine. Build the image:

```bash
docker build -t github-actions-backend-test:local .
```

The image installs only runtime dependencies from `uv.lock`, using the package
index configured in `pyproject.toml`. Local virtual environments, Git history,
and environment variable files are excluded from the build context.

Stop any local API already using port 8000, then start the container:

```bash
docker run --rm \
  -p 127.0.0.1:8000:8000 \
  github-actions-backend-test:local
```

In another terminal, run:

```bash
curl -i http://127.0.0.1:8000/hello
```

Expected: HTTP 200 with `{"message":"Hello, GitHub Actions!"}` and
`Hello API was called` in the container output.

Stop the container with Ctrl+C. The container is automatically removed;
the built image remains available locally. No image is pushed to a registry.

## GitHub Actions

[Backend CI/CD](.github/workflows/ci-cd.yml) runs lint, formatting, and unit tests
on pull requests targeting `main`, skipping Docker packaging and deployment.
Updates to `main` run the same checks, build a Docker image tagged with the commit
SHA, and save it as `backend-image.tar`.

The tar file is uploaded to GitHub Actions artifact storage under the workflow
run, named `backend-image-<commit SHA>` and retained for one day. It is not
committed to the repository or pushed to a container registry. View or download
it in the workflow run's Artifacts section.

After CI succeeds, the `Deploy dev (mock)` job downloads the artifact from that
same run, loads the image without rebuilding, and verifies its image ID. It uses
the `dev` GitHub Environment and writes a mock deployment summary, but does not
deploy to any external service. Configure the `dev` environment to allow `main`.

Pushing a new feature branch alone does not trigger this workflow.

Manual runs become available once the workflow is on the default branch.
Manual runs on `main` also package and mock-deploy; other branches run only the
checks.
Docker build failures are therefore detected after merging, not by PR checks.