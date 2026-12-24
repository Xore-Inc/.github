# Xore-Inc/.github

The organization's [public profile](profile/README.md) and the files GitHub uses for every repository of Xore-Inc that has none of its own.

| Path | What it is |
|---|---|
| `profile/` | the page at [github.com/Xore-Inc](https://github.com/Xore-Inc) |
| `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md` | default community files |
| `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | default issue forms and pull request template |
| `.github/VULNERABILITY_REPORT.yml` | default form for private vulnerability reports |
| `workflow-templates/` | starter workflows offered under Actions, New workflow |
| `labels/`, `scripts/labels.py` | the labels every repository should have |
| `docs/GITHUB-FEATURES.md` | what GitHub offers organizations and what is used here |

A repository's own file wins over the default. A repository with anything in its own `.github/ISSUE_TEMPLATE` gets none of the default issue forms. A licence can't be shared this way.

Shared reusable workflows live in [apiary-build](https://github.com/Xore-Inc/apiary-build/tree/main/.github/workflows), not here.

## Change something

```bash
python3 scripts/pictures.py          # after a change to a picture
pip install -r .github/requirements-ci.txt
python3 scripts/check.py             # links, forms, starter workflows, pictures
```

`main` only changes through a pull request, and every action is pinned to a full commit.
