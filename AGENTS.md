# AGENTS.md

An OVOS pipeline plugin that compliments polite requests and reprimands foul language.
It observes each utterance and never claims it.

## Map

| Path | Content |
|---|---|
| `ovos_good_manners_pipeline_plugin/opm.py` | The plugin: `GoodMannersPipeline`, its settings and its bus handler. |
| `ovos_good_manners_pipeline_plugin/version.py` | Version block that the release workflows change. |
| `ovos_good_manners_pipeline_plugin/locale/<lang>/` | Word lists, reply dialogs and `skill.json`. |
| `scripts/import_wordlists.py` | Builds `foul_language.voc` and `slurs.voc`. Needs a network connection. |
| `scripts/overrides/<lang>.json` | Hand corrections for the built lists. |
| `tests/test_pipeline.py` | Behavior tests. |
| `tests/test_golden.py`, `tests/golden/` | One classification test for each corpus line. |
| `docs/` | User and contributor pages, and `check_examples.py`. |

## Setup and test

The tests come from `.github/workflows/build-tests.yml` (extra `test`, path `tests`).

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest tests
```

`.github/workflows/lint.yml` runs `ruff check`.

```bash
uvx ruff check
```

Check the documentation tables against the source:

```bash
python3 docs/check_examples.py
```

## Rules that the tests enforce

- `match()` returns `None` for every utterance.
- An intent probe (`intent.service.intent.get`) gets no reply.
- A reply to a slur repeats no word.
- One utterance counts one time, also when the core calls `match()` for several languages.
- Each session has its own state.
- Each locale folder has the five `.dialog` files and the five `.voc` files of `tests/test_pipeline.py`.
- Each locale folder has a `skill.json` with the plugin `skill_id`, `name`, `description`, `examples` and `tags`.
- Each line of `tests/golden/<lang>.jsonl` gets the classification that it names.

## Other workflow checks

`coverage.yml`, `license_check.yml`, `locale-check.yml`, `opm-check.yml`, `pip_audit.yml`,
`release-preview.yml` and `repo-health.yml` call the shared workflows of `OpenVoiceOS/gh-automations`.

## Release

A merged pull request to `dev` publishes a prerelease (`release_workflow.yml`).
A pull request that changes only documentation publishes none.
Documentation here means Markdown and images in `docs/`, and Markdown files in the root except `CHANGELOG.md` and `LICENSE.md`.
Do not edit `version.py` or `CHANGELOG.md` by hand.
