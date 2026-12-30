# What it matches

<!-- agent-hint
covers: which utterances the plugin marks as polite, foul or slur, and the limits of the word matching
source: ovos_good_manners_pipeline_plugin/opm.py, ovos_good_manners_pipeline_plugin/locale/, tests/golden/, tests/test_pipeline.py
generated: no
verify: python3 docs/check_examples.py
see: replies.md, languages.md
-->

This page says which utterances the plugin marks as polite, foul or a slur.
The plugin uses word lists, not a trained model.

## Examples

Each row is also a row of the test corpus in [`tests/golden/`](../tests/golden/).

| Language | Utterance | Result | Words found |
|---|---|---|---|
| `en-us` | `what time is it` | `none` | |
| `en-us` | `can you turn off the lights` | `none` | |
| `en-us` | `she graduated summa cum laude` | `none` | |
| `en-us` | `excuse me, what time is it` | `polite` | |
| `en-us` | `damn it` | `foul` | `damn` |
| `en-us` | `fuck this shit` | `foul` | `fuck`, `shit` |
| `de-de` | `wo kaufe ich schmuck` | `none` | |
| `de-de` | `entschuldigung, wie spät ist es` | `polite` | |
| `de-de` | `was für ein scheißwetter` | `foul` | `scheißwetter` |
| `da-dk` | `fortæl en røverhistorie` | `none` | |
| `da-dk` | `må jeg bede om vejrudsigten` | `polite` | |
| `da-dk` | `start min lortebil` | `foul` | `lortebil` |

## Rules

- The plugin reads the first transcription of each utterance.
- It uses the word lists of the language of the utterance.
- A match ignores letter case and covers whole words. A list entry can be a phrase of several words.
- When two entries of the same list start at the same place, the longer entry wins.
- A word that starts with an entry of `foul_prefixes.voc` is foul language. This finds compounds such as `lortebil`.
- The plugin searches the prefix list separately. A listed phrase that contains such a word also gives that word.
  For example, `shit head` gives `shit head` and `shit`. The reply then names both.
- A slur wins over foul language, and foul language wins over a polite phrase.
- The plugin counts a repeated word one time.

| Result | Word list | Dialog of the reply |
|---|---|---|
| `slur` | `slurs.voc` | `said_slur` |
| `foul` | `foul_language.voc`, `foul_prefixes.voc` | `said_foul_word` or `said_foul_language` |
| `polite` | `polite_words.voc` | `was_polite`, after enough polite utterances |

## Words the lists leave out

The English lists leave out words of ordinary questions, such as `sex`, `nude`, `jesus`, `bloody` and `cum`.

A plain command is not a polite request.
For example, `can you`, `kannst du` and `kan du` are not polite phrases.

## Limits

- The plugin has no list of insults. It never speaks `said_insult.dialog`. An insult word such as `asshole` counts as foul language.
- A compound that starts with a prefix counts as foul language, unless `slurs.voc` holds the whole compound. The reply then repeats the compound.
- A polite phrase counts in any position. For example, `what would you do` counts as polite.
- The match is on the text. A spelling that is not in a list does not match, unless it starts with a prefix.

---

[Home](index.md) · [Next →](replies.md)
