# Languages and word lists

<!-- agent-hint
covers: supported languages, the files of a locale folder, the word list builder and the test corpus
source: ovos_good_manners_pipeline_plugin/locale/, scripts/import_wordlists.py, scripts/overrides/, tests/test_pipeline.py, tests/test_golden.py
generated: no
verify: python3 docs/check_examples.py
see: matching.md
-->

This page says which languages work and how to change their word lists.

## Supported languages

| Language | Locale folder | Support |
|---|---|---|
| pt-PT | | Not supported |
| pt-BR | | Not supported |
| es-CO | | Not supported |
| fr-FR | | Not supported |
| it-IT | | Not supported |
| de-DE | `de-de` | Supported |
| nl-NL | | Not supported |
| da-DK | `da-dk` | Supported |
| kab | | Not supported |
| hi-IN | | Not supported |
| bn-IN | | Not supported |
| mwr | | Not supported |
| en-US | `en-us` | Supported |

For a language without support, the plugin says nothing.
[Issue 12](https://github.com/OpenVoiceOS/ovos-good-manners-pipeline-plugin/issues/12) tracks word lists for more languages, for example `nl`, `fr`, `es` and `it`.

`ovos-workshop` selects the locale folder for a language tag.
A regional tag such as `en-GB` or `de-AT` uses the folder of the same language.
It can also give a folder to a close language.

## Files of a language

Each folder in [`locale/`](../ovos_good_manners_pipeline_plugin/locale/) holds these files. The tests require them.

| File | Content |
|---|---|
| `foul_language.voc` | Ordinary swear words. The reply repeats them. |
| `foul_prefixes.voc` | Word starts for compound swear words. The file can have no entry. |
| `slurs.voc` | Slurs about groups of people. The reply does not repeat them. |
| `polite_words.voc` | Polite phrases. |
| `and.voc` | The word that joins two swear words. |
| `said_foul_word.dialog` | Reply for one foul word, with `{{foul_word}}`. |
| `said_foul_language.dialog` | Reply for several foul words, with `{{foul_words}}`. |
| `said_slur.dialog` | Reply for a slur. |
| `said_insult.dialog` | The plugin does not speak this dialog. |
| `was_polite.dialog` | Compliment. |
| `skill.json` | Name, description, examples and tags. |

A `.voc` file has one entry per line. A line that starts with `#` is a comment.

## Polite phrases

The polite phrases are written by hand.
The `en-us` file names its source: the politeness strategies of Danescu-Niculescu-Mizil et al. (2013).
See the [sudhof/politeness](https://github.com/sudhof/politeness) repository.
The German and Danish files also name the Stanford politeness strategies.

## Build the foul and slur lists

[`scripts/import_wordlists.py`](../scripts/import_wordlists.py) writes `foul_language.voc` and `slurs.voc`.
It downloads the source lists, so it needs a network connection.

```bash
python scripts/import_wordlists.py          # all languages
python scripts/import_wordlists.py da-dk    # one language
```

- English comes from [dsojevic/profanity-list](https://github.com/randolf/profanity-list). Its tags sort slurs into `slurs.voc`.
- German and Danish start from [LDNOOBW](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words). That list has no tags.
- Hand corrections are in [`scripts/overrides/`](../scripts/overrides/), with the keys `foul`, `slurs` and `remove`.
- The script keeps each word that a `.voc` file has, unless `remove` names it.
- A word on both lists goes to `slurs.voc`.

The script does not use [cuss](https://github.com/wooorm/cuss) or the English LDNOOBW list.
They mix ethnic slurs with ordinary words and search terms.

## Test corpus

[`tests/golden/`](../tests/golden/) has one file for each language, with one utterance per line.

```json
{"utterance": "could you turn off the lights", "expect": "polite"}
{"utterance": "fuck this shit", "expect": "foul", "foul_words": ["fuck", "shit"]}
```

`expect` is `none`, `polite`, `foul` or `slur`.
The `none` rows hold ordinary requests and look-alike words that must not get a reply.

## References

- Cristian Danescu-Niculescu-Mizil, Moritz Sudhof, Dan Jurafsky, Jure Leskovec and Christopher Potts (2013).
  A computational approach to politeness with application to social factors.
  Proceedings of the 51st Annual Meeting of the Association for Computational Linguistics, pages 250-259. arXiv:1306.6078.

---

[← Prev](replies.md) · [Home](index.md)
