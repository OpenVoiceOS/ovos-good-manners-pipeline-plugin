# Good Manners

<!-- agent-hint
covers: what the pipeline plugin does, how to install it, its pipeline position and its settings
source: ovos_good_manners_pipeline_plugin/opm.py, ovos_good_manners_pipeline_plugin/locale/en-us/, tests/golden/en-us.jsonl, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) pipeline plugin reacts to the manners of the person who speaks.
It compliments polite requests and reprimands foul language.
It never claims an utterance, so the rest of the pipeline answers the request as usual.

## What it does

The plugin speaks after the utterance is handled.

| You say | The plugin says, for example |
|---|---|
| `what the fuck is the time` | `avoid using the word fuck, it makes you look bad` |
| `fuck this shit` | `fuck and shit are such ugly words` |
| `could you turn off the lights` | `you are very polite` |

The compliment needs four polite utterances by default.
Each reply is one line of a dialog file, picked at random.
A reply to a slur does not repeat the word.

The plugin has word lists for English, German and Danish.
For example, `könntest du das licht ausmachen` and `vil du ikke lige sige hvad klokken er` count as polite.

## Install

```bash
uv pip install ovos-good-manners-pipeline-plugin
```

Run this command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

Release 0.0.2 requires `ovos-plugin-manager` below version 3.
The prerelease 0.0.3a1 accepts `ovos-plugin-manager` 3.
In an environment that has version 3, use `uv pip install --prerelease=allow ovos-good-manners-pipeline-plugin`.

## Configuration

Put the plugin first in `intents.pipeline` in `mycroft.conf`.
A stage that comes before it and matches an utterance hides that utterance from the plugin.

```json
{
  "intents": {
    "pipeline": [
      "ovos-good-manners-pipeline-plugin",
      "ovos-stop-pipeline-plugin-high",
      "ovos-converse-pipeline-plugin",
      "..."
    ],
    "ovos-good-manners-pipeline-plugin": {
      "polite_threshold": 4,
      "polite_timeout": 10,
      "max_delay": 20
    }
  }
}
```

Replace `"..."` with the other entries of your pipeline.

| Setting | Default | Effect |
|---|---|---|
| `polite_threshold` | `4` | Number of polite utterances that earns a compliment. |
| `polite_timeout` | `10` | Minutes. A longer gap between two polite utterances starts the count again. |
| `max_delay` | `20` | Seconds. The plugin drops a reply when the utterance takes longer to handle. |

The pipeline belongs to the session.
A client that sends its own `session.pipeline`, for example a HiveMind satellite, selects whether the plugin runs for it.

## Documentation

| Page | What you get there |
|---|---|
| [What it matches](docs/matching.md) | Example utterances, the matching rules and the limits. |
| [Replies](docs/replies.md) | When the plugin speaks, what it says and the bus messages. |
| [Languages and word lists](docs/languages.md) | Supported languages, locale files, the list builder and the test corpus. |
| [Building your pipeline](https://openvoiceos.github.io/beta-technical-manual/building-your-pipeline/) | OVOS technical manual: how the `intents.pipeline` list works. |

## Credits

- [JarbasAl](https://github.com/JarbasAl), author of the original Mycroft skill.
- [gras64](https://github.com/gras64), German translation.
- [andlo](https://github.com/andlo), pipeline plugin, word lists and test corpus.
- Word lists: [dsojevic/profanity-list](https://github.com/randolf/profanity-list) (MIT) and [LDNOOBW](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words) (CC-BY-4.0, by Shutterstock).

## License

Apache 2.0, see [LICENSE.md](LICENSE.md).
