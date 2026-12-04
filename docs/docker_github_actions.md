# Docker-based GitHub Actions CI

This project now runs its pytest suite inside the same Docker image locally and in GitHub Actions.

## What was implemented

- **Dockerfile:** Uses `python:3.12-slim`, installs requirements and the package in editable mode, copies tests, runs as the unprivileged `appuser`, and defaults to `pytest -v`.
- **.dockerignore:** Keeps the build context small and excludes virtual environments, Git metadata, IDE folders, caches, builds, and documentation; `README.md` remains included because the editable package metadata reads it.
- **CI workflow:** Uses Docker Buildx and `docker/build-push-action`, loads the image locally in Actions, caches layers with GitHub Actions cache, and runs it with `docker run --rm todo-demo:ci`.
- **Local parity:** Building and running the image reproduces the CI test environment.

## Local commands

```bash
# Build the test image
docker build -t todo-demo:ci .

# Run the default test command (pytest -v)
docker run --rm todo-demo:ci

# Run a different command inside the image
docker run --rm todo-demo:ci pytest -v

# Run the CLI
docker run --rm todo-demo:ci todo list

# Traditional local workflow
docker build -t todo-demo:ci .
```

For native development, the existing virtual environment workflow remains useful:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pytest -v
```

## How the Actions steps work

1. **Checkout** downloads the repository contents onto the runner.
2. **Set up Docker Buildx** provides Docker's enhanced builder with support for caching and efficient image construction.
3. **Build test image** sends the repository to Buildx. `load: true` puts the resulting image into the runner's local Docker daemon, `todo-demo:ci` names it, and `cache-from/cache-to: type=gha` restores and stores BuildKit layers in GitHub Actions cache.
4. **Run tests in container** starts the image. Docker uses the Dockerfile's default `CMD` and pytest determines the workflow success or failure.

## Docker good practices

- The image runs as a dedicated non-root user.
- Dependencies are installed before tests and application files are copied in useful layers.
- `.dockerignore` removes unrelated local state and keeps build contexts small.
- `--no-cache-dir` avoids retaining pip's download cache in the image.
- `--rm` removes the test container after it exits.
- Pinning the Python major/minor image and separating dependency and test copies makes results reproducible and cache-friendly.

## Optional GHCR next steps

To publish an image to the GitHub Container Registry (GHCR), add repository permissions and login/build steps:

```yaml
permissions:
  contents: read
  packages: write
```

```yaml
- name: Log in to GHCR
  uses: docker/login-action@v3
  with:
    registry: ghcr.io
    username: ${{ github.actor }}
    password: ${{ secrets.GITHUB_TOKEN }}

- name: Push image
  uses: docker/build-push-action@v6
  with:
    context: .
    push: true
    tags: ghcr.io/${{ github.repository_owner }}/todo-demo:latest
```

GHCR package visibility and organization settings may require additional configuration.

## Troubleshooting

- **Docker unavailable:** Confirm Docker Desktop or Docker Engine is running and that `docker build` works locally.
- **Permission denied:** Ensure Docker has permission to access the engine. The test image itself is configured to run unprivileged.
- **Image is stale:** Rebuild with `docker build --no-cache -t todo-demo:ci .` for a complete rebuild.
- **GHA cache misses:** Cache exports are network-dependent and can be repopulated after a first run; normal cache misses do not invalidate the Docker build.
- **Tests pass locally but not in CI:** Run the image command exactly as CI does: `docker build -t todo-demo:ci . && docker run --rm todo-demo:ci`.
- **Editable install cannot find README:** README is explicitly included in the Docker build context and copied into `/app` before `pip install -e .`.
