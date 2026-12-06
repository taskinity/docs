# [docs.taskinity.com](https://docs.taskinity.com/)

Publiczna dokumentacja platformy **Taskinity** (`taskinity.com`, `api.taskinity.com`, `taskinity/python`) zbudowana w **MkDocs Material** wraz z indeksem [docs/llms.txt](docs/llms.txt) oraz audytem porządkowym repozytoriów [docs/cleanup-audit.md](docs/cleanup-audit.md).

## Budowanie i podgląd lokalny

```bash
make build
make serve
```

## Dry-run wdrożenia na Plesk (`docs.taskinity.com`)

```bash
./scripts/plesk-publish.sh plan
```
