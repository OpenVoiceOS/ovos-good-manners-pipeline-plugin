"""Compare the tables of README.md and docs/ with the source files.

Reads the sources as text or as an AST and imports nothing from the package.
Exits 1 when a table and its source differ.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "ovos_good_manners_pipeline_plugin"
LOCALE = PACKAGE / "locale"
errors = []


def same(label, documented, source):
    print(f"compared: {label}")
    if documented != source:
        errors.append(f"{label}\n  documented: {documented}\n  source:     {source}")


def constants(path):
    out = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return out


def table(page, header):
    """Rows of the markdown table of `page` whose first line is `header`."""
    lines = (ROOT / page).read_text(encoding="utf-8").splitlines()
    rows = []
    for line in lines[lines.index(header) + 2:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip("|").split("|")])
    if not rows:
        raise SystemExit(f"empty table in {page}: {header}")
    return rows


def ticked(cell):
    return re.findall(r"`([^`]*)`", cell)


def lines_of(lang, name):
    text = (LOCALE / lang / name).read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines()
            if line.strip() and not line.startswith("#")]


def golden(lang):
    path = ROOT / "tests" / "golden" / f"{lang}.jsonl"
    text = path.read_text(encoding="utf-8")
    rows = [json.loads(line) for line in text.splitlines() if line.strip()]
    return {r["utterance"]: (r["expect"], r.get("foul_words", [])) for r in rows}


code = constants(PACKAGE / "opm.py")
defaults = code["DEFAULT_CONFIG"]
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
plugin_id = next(iter(project["entry-points"]["opm.pipeline"]))
readme = (ROOT / "README.md").read_text(encoding="utf-8")

# README: install line, mycroft.conf block, settings table
same("package name in the install line",
     re.search(r"^uv pip install (\S+)$", readme, re.M).group(1), project["name"])
intents = json.loads(re.search(r"```json\n(.*?)```", readme, re.S).group(1))["intents"]
same("first pipeline entry", intents["pipeline"][0], plugin_id)
same("mycroft.conf block", intents[plugin_id], defaults)
same("settings table",
     {ticked(r[0])[0]: int(ticked(r[1])[0]) for r in table("README.md", "| Setting | Default | Effect |")},
     defaults)

# README: example replies come from the dialog files and the corpus
dialogs = {p.stem: lines_of("en-us", p.name) for p in (LOCALE / "en-us").glob("*.dialog")}
for said, reply in table("README.md", "| You say | The plugin says, for example |"):
    utterance, reply = ticked(said)[0], ticked(reply)[0]
    expect, words = golden("en-us")[utterance]
    if expect == "polite":
        name, values = "was_polite", {}
    elif len(words) == 1:
        name, values = "said_foul_word", {"foul_word": words[0]}
    else:
        joiner = lines_of("en-us", "and.voc")[0]
        name = "said_foul_language"
        values = {"foul_words": f"{', '.join(words[:-1])} {joiner} {words[-1]}"}
    rendered = []
    for line in dialogs[name]:
        for key, value in values.items():
            line = line.replace("{{%s}}" % key, value)
        rendered.append(line)
    same(f"README reply to '{utterance}' is a line of {name}", reply in rendered, True)

sentences = ticked(re.search(r"^For example, (.*) count as polite\.$", readme, re.M).group(1))
for lang, utterance in zip(("de-de", "da-dk"), sentences, strict=True):
    same(f"README polite sentence {lang} '{utterance}'", golden(lang).get(utterance), ("polite", []))

# matching.md: examples and left-out words
for lang, utterance, result, words in table("docs/matching.md",
                                            "| Language | Utterance | Result | Words found |"):
    lang, utterance = ticked(lang)[0], ticked(utterance)[0]
    same(f"corpus row {lang} '{utterance}'",
         (ticked(result)[0], ticked(words)), golden(lang).get(utterance))
listed = set(lines_of("en-us", "foul_language.voc") + lines_of("en-us", "slurs.voc"))
matching = (ROOT / "docs/matching.md").read_text(encoding="utf-8")
left_out = re.search(r"words of ordinary questions, such as (.*)\.$", matching, re.M)
same("left-out words found in the en-us lists", sorted(listed & set(ticked(left_out.group(1)))), [])
phrase, word = re.search(r"`([^`]*)` gives `\1` and `([^`]*)`", matching).groups()
same(f"phrase '{phrase}' and its prefix '{word}' are in the en-us lists",
     (phrase in lines_of("en-us", "foul_language.voc"),
      phrase.startswith(word) and word in lines_of("en-us", "foul_prefixes.voc")), (True, True))

# replies.md: dialog lines and bus messages
for name, lines in table("docs/replies.md", "| Dialog | Lines |"):
    name = ticked(name)[0]
    same(f"en-us lines of {name}", ticked(lines), dialogs[name])
bus = [ticked(r[0])[0] for r in table("docs/replies.md", "| Message | Direction | Use |")]
same("incoming bus messages", bus[:2], [code["UTTERANCE_HANDLED"], *code["PROBE_TOPICS"]])

# languages.md: supported folders and required files
languages = table("docs/languages.md", "| Language | Locale folder | Support |")
same("locale folders", sorted(t for r in languages for t in ticked(r[1])),
     sorted(p.name for p in LOCALE.iterdir() if p.is_dir()))
for tag, folder, support in languages:
    same(f"support cell of {tag}", support, "Supported" if ticked(folder) else "Not supported")
tests = constants(ROOT / "tests" / "test_pipeline.py")
required = sorted([f"{n}.dialog" for n in tests["DIALOGS"]] +
                  [f"{n}.voc" for n in tests["VOCABS"]] + ["skill.json"])
same("files of a language",
     sorted(ticked(r[0])[0] for r in table("docs/languages.md", "| File | Content |")), required)

if errors:
    print("\n".join(["", "DIFFERENCES:", *errors]))
    sys.exit(1)
print("all documented tables match the source")
