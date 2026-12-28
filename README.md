# Xore-Inc/.github

The organization's [public profile](profile/README.md) and the files GitHub uses for every repository of Xore-Inc that has none of its own.

| Path | What it is |
|---|---|
| `profile/` | the page at [github.com/Xore-Inc](https://github.com/Xore-Inc) |
| [`HOW-TO-OPEN-AN-ISSUE.md`](HOW-TO-OPEN-AN-ISSUE.md) | how to report a fault, an idea or a question, and what we may do with it |
| `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md` | default community files |
| `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | default issue forms and pull request template |
| `.github/VULNERABILITY_REPORT.yml` | default form for private vulnerability reports |
| `workflow-templates/` | starter workflows offered under Actions, New workflow |
| `labels/`, `scripts/labels.py` | the labels every repository should have |
| `docs/GITHUB-FEATURES.md` | what GitHub offers organizations and what is used here |

A repository's own file wins over the default. A repository with anything in its own `.github/ISSUE_TEMPLATE` gets none of the default issue forms. So no public repository keeps forms of its own: the notice in them is written here, and `scripts/check.py` holds every form to the text of the page. A licence can't be shared this way.

Shared reusable workflows live in [apiary-build](https://github.com/Xore-Inc/apiary-build/tree/main/.github/workflows), not here.

## Change something

```bash
python3 scripts/pictures.py          # after a change to a picture
pip install -r .github/requirements-ci.txt
python3 scripts/check.py             # links, forms, the notice, starter workflows, pictures
```

`main` only changes through a pull request, and every action is pinned to a full commit.
