# [docs.taskinity.com](https://docs.taskinity.com/)

Publiczna dokumentacja platformy **Taskinity** (`taskinity.com`, `api.taskinity.com`, `taskinity/python`) zbudowana w **MkDocs Material** wraz z indeksem [docs/llms.txt](docs/llms.txt) oraz audytem porządkowym repozytoriów [docs/cleanup-audit.md](docs/cleanup-audit.md).

## Budowanie i podgląd lokalny

```bash
make build
make serve
```

## Sprawdzanie przykładów REST

Test wysyła przykłady ze strony [docs/surfaces/rest-api.md](docs/surfaces/rest-api.md) do prawdziwego lokalnego serwera
i porównuje odpowiedzi. Wersję `taskinity` przypina `tests/requirements.txt`; zmień ją razem ze stroną.

```bash
pip install -r tests/requirements.txt
python -m unittest discover -s tests -v
```

## Dry-run wdrożenia na Plesk (`docs.taskinity.com`)

```bash
./scripts/plesk-publish.sh plan
```

## Indeks dokumentacji i kontraktów

- [docs/README.md](docs/README.md) — indeks stron i artefaktów repozytorium.
- [errors/README.md](errors/README.md) — katalog błędów (`wellmanifest/logs`).
