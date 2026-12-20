# The multiplayer AI cast

A shared cast of named actors for scenarios about systems where people and AI agents work together.

Since Rivest, Shamir and Adleman (1978), security writing has had Alice and Bob, later joined by Mallory: two parties and an adversary on a wire. A multiplayer system with agents has more kinds of actor. An assistant acts for a person, an orchestrator dispatches workers, a verifier checks their work, a scheduler acts on a clock, and agents fail in ways people rarely do. This cast gives each of those roles a name, so a scenario shows who acted, for whom, and in what capacity:

> Pinky, for Bob, writes the change and proposes it. Cerberus (verifier) runs the document's checks. Thoth (reviewer) writes that the new prices contradict the FAQ. Alice rejects the proposal.

Several of the names are funny by design. A design review with Pinky, Igor and the Black Knight in it is more fun, and the names stick.

## Contents

- [CAST.md](CAST.md): the cast, the rules and how to write a scenario with it.
- [skills/cast](skills/cast): an agent skill that makes a coding agent use the cast when it writes scenarios.
- [llms.txt](llms.txt): pointers for LLM tools.

## Install the skill

For Claude Code, from a clone of this repo:

```sh
cp -RL skills/cast ~/.claude/skills/cast
```

`-L` copies `CAST.md` into the skill; in the repo it is a symlink to the file at the root.

## Contributing

Take the cast as it stands, or fork it. The names matter less than agreeing on them. If it is missing a role or a failure mode, [open an issue](https://github.com/generallyuseful-ai/multiplayer-ai-cast/issues).

## License

[CC BY 4.0](LICENSE).
