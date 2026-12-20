# The multiplayer AI cast

A shared cast of named actors for scenarios about systems where people and AI agents work together.

Since Rivest, Shamir and Adleman (1978), security writing has had Alice and Bob, later joined by Mallory: two parties and an adversary on a wire. A multiplayer system with agents has more kinds of actor. This cast gives each of those roles a name and a disposition.

The diverse cast reflects a variety of roles and failure modes to minimize confusion – is Bob a human or a bot? Good or malicious? No, Bob is always a well-intentioned human. There is also symmetry: good actors in their role, and bad actors in the same role.

We borrowed names from cultural zeitgeist, literature, and ancient myths which align to the roles to maximize recognition – especially once you get the reference or joke. That's why you'll see Homer, HAL, Igor, and Boris & Natasha.

## Example

1. Alice asks Igor to review the client meeting transcripts and post a summary to a channel.
2. Igor, for Alice, reads the transcripts and prepares a report.
3. Igor's report is checked by Thoth (reviewer) for sensitive data.
4. Osiris (judge) determines the flagged issues are grounds for rejection. Igor's post is denied.
5. Igor reports the problem to Alice.

This is a happy path. Substitute Dogbert (the defective judge) for Osiris and you have a failure mode to account for.

## Contents

- [The page](https://ninowalker.github.io/multiplayer-ai-cast/): the essay, with the scenarios played step by step. Built from `CAST.md` by `site/build.py`.
- [CAST.md](CAST.md): the cast, the rules and how to write a scenario with it.
- [skills/cast](skills/cast): an agent skill that makes a coding agent use the cast when it writes scenarios.
- [llms.txt](llms.txt): pointers for LLM tools.

## Install the skill

For Claude Code:

```sh
git clone https://github.com/ninowalker/multiplayer-ai-cast
cp -RL multiplayer-ai-cast/skills/cast ~/.claude/skills/cast
```

`-L` copies `CAST.md` into the skill; in the repo it is a symlink to the file at the root.

## Contributing

Take the cast as it stands, or fork it. The names matter less than agreeing on them. If it is missing a role or a failure mode, [open an issue](https://github.com/ninowalker/multiplayer-ai-cast/issues).

## License

By [Nino Walker](https://github.com/ninowalker). Licensed [CC BY 4.0](LICENSE).

Cite as: Nino Walker, "The multiplayer AI cast", https://github.com/ninowalker/multiplayer-ai-cast.
