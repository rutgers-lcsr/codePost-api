FROM python:3.12 AS api

WORKDIR /opt/app

COPY pyproject.toml poetry.lock* /opt/app/


# Poetry lives in its own venv, pinned: sharing site-packages with the project let
# `poetry install` downgrade poetry's own transitive deps (e.g. cffi), and the
# parallel installer's `pip uninstall` subprocess can crash on packages that are
# still mid-extraction (attrs → "module 'attr.setters' has no attribute 'pipe'").
RUN python -m venv /opt/poetry && /opt/poetry/bin/pip install "poetry==2.4.1"
# Install from the committed poetry.lock — don't delete it, or builds float to the newest
# releases on PyPI and can break with no change on our side.
RUN /opt/poetry/bin/poetry config virtualenvs.create false \
    && /opt/poetry/bin/poetry install --no-root

COPY . .

RUN python manage.py collectstatic --no-input

RUN chmod +x init.sh

# API runs as root — requires Docker socket access and write access to NFS-mounted volumes
# --max-requests recycles each worker periodically: a worker never returns memory to the OS
# after a large response, so without recycling it stays at its high-water mark indefinitely.
CMD ["/opt/app/init.sh", "gunicorn", "--workers=4", "--worker-class", "uvicorn_worker.UvicornWorker", "--max-requests", "1000", "--max-requests-jitter", "100", "codepost.asgi:application", "--bind", "0.0.0.0:8000"]

FROM python:3.12 AS worker

COPY --from=api /opt/app /opt/app
WORKDIR /opt/app


COPY pyproject.toml poetry.lock* /opt/app/
WORKDIR /opt/app


# Isolated + pinned poetry — see comment in the api stage.
RUN python -m venv /opt/poetry && /opt/poetry/bin/pip install "poetry==2.4.1"
RUN /opt/poetry/bin/poetry config virtualenvs.create false \
    && /opt/poetry/bin/poetry install --no-root

RUN pip install celery

COPY . .

# Worker runs as root — requires Docker socket access for autograder containers
# wait_for_db first: celery's Django fixup runs the system checks at boot, and Django 6.1's
# checks open a DB connection — a DB that is still starting would crash-loop the worker.
CMD ["sh", "-c", "python manage.py wait_for_db && celery --app autograder worker --loglevel info --concurrency ${CELERY_CONCURRENCY:-4} --task-events"]

FROM python:3.12 AS flower
COPY --from=api /opt/app /opt/app
WORKDIR /opt/app


COPY pyproject.toml poetry.lock* /opt/app/
WORKDIR /opt/app


# Isolated + pinned poetry — see comment in the api stage.
RUN python -m venv /opt/poetry && /opt/poetry/bin/pip install "poetry==2.4.1"
RUN /opt/poetry/bin/poetry config virtualenvs.create false \
    && /opt/poetry/bin/poetry install --no-root
RUN pip install celery

COPY . .

RUN adduser --disabled-password --no-create-home --gecos '' appuser
USER appuser

CMD ["celery", "--app", "autograder", "flower"]
