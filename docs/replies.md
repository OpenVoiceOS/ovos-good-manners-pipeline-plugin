# Replies

<!-- agent-hint
covers: when the plugin speaks, the reply dialogs, the polite count, sessions and bus messages
source: ovos_good_manners_pipeline_plugin/opm.py, ovos_good_manners_pipeline_plugin/locale/en-us/
generated: no
verify: python3 docs/check_examples.py
see: matching.md
-->

This page says when the plugin speaks and what it says.

## When it speaks

```mermaid
flowchart TD
    A[utterance] --> B[plugin records a result and declines]
    B --> C[the later pipeline stages handle the utterance]
    C --> D[ovos.utterance.handled]
    D --> E{a reply waits, within max_delay?}
    E -->|yes| F[plugin speaks]
    E -->|no| G[silence]
```

The plugin declines every utterance.
It keeps the reply until the `ovos.utterance.handled` message of that utterance arrives.

## What it says

The reply is one line of the dialog file, picked at random.
These are the `en-us` lines.

| Dialog | Lines |
|---|---|
| `said_foul_word` | `{{foul_word}} is such an ugly word` `avoid using the word {{foul_word}}, it makes you look bad` |
| `said_foul_language` | `{{foul_words}} are such ugly words` `avoid using the words {{foul_words}}, makes you look bad` |
| `said_slur` | `please don't use words like that` `words like that hurt people, please don't use them` `that kind of language is hurtful, please leave it out` |
| `was_polite` | `you are very polite` `thank you for being polite` `you are a nice person` `you treat me with respect, thank you` `thank you for treating me so well` `thank you for asking nicely` `you have really good manners, i like you` |

One foul word uses `said_foul_word`.
Two or more words use `said_foul_language`.
The plugin joins them with commas and the word of `and.voc`.
One utterance gets at most one reply.

## The polite count

- The count goes up by one for each polite utterance.
- At `polite_threshold`, the plugin compliments you and sets the count to zero.
- A slur or foul language sets the count to zero.
- A neutral utterance does not change the count.
- A gap of more than `polite_timeout` minutes between two polite utterances starts the count again.

The count is in memory, so a restart sets it to zero.

## When a reply is dropped

- The `ovos.utterance.handled` message arrives more than `max_delay` seconds after the plugin saw the utterance. A long skill action can cause this.
- The same session sends the next utterance before that message arrives.

The plugin ignores an `ovos.utterance.handled` message that has the `utterance_id` of another utterance.

## Sessions

Each session id has its own polite count and waiting reply.
A message without a session uses the id `default`.

## Bus messages

The plugin also ignores intent probes, because a probe is not something that a person said.
It counts one utterance one time when `intents.multilingual_matching` calls it for several languages.

| Message | Direction | Use |
|---|---|---|
| `ovos.utterance.handled` | in | The plugin speaks the waiting reply. |
| `intent.service.intent.get` | in, through the pipeline | Intent probe. The plugin ignores it. |
| `speak` | out | The reply, sent with `speak()` of `ovos-workshop`. A release with specification topic names sends `ovos.utterance.speak`. |

The `meta` field of the reply holds the dialog name in `dialog` and its values in `data`.

## Language of the reply

The plugin takes the reply text from the language of the utterance.
It does not pass that language to `speak()`.
`ovos-workshop` therefore takes the `lang` field from the `ovos.utterance.handled` message and its session.

---

[← Prev](matching.md) · [Home](index.md) · [Next →](languages.md)
