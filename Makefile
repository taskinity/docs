PY ?= python3
VENV ?= /home/tom/github/personauth/docs/.venv
SITE_DIR ?= site
PORT ?= 8000

.PHONY: install serve build clean

install:
	$(PY) -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -r requirements.txt

serve:
	$(VENV)/bin/mkdocs serve --dev-addr 127.0.0.1:$(PORT) --strict

build:
	$(VENV)/bin/mkdocs build --strict --site-dir $(SITE_DIR)

clean:
	rm -rf $(SITE_DIR) .cache
