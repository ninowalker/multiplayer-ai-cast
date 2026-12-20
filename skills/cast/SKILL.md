---
name: cast
description: The multiplayer AI cast, fixed names for people, AI agents and failure modes. Use when writing a scenario, design question, test case or threat model in which people and agents act in a shared system.
---

# Cast

Read [CAST.md](CAST.md) before naming an actor. It holds the tables, the rules and a worked scenario; follow its Rules and "Writing a scenario" sections.

Choose each actor by its role in the tables, never by how the name sounds. When the scenario needs a role or failure the tables lack, write the role in plain words ("the billing agent") and tell the user the cast has no name for it; new names are proposed at https://github.com/generallyuseful-ai/multiplayer-ai-cast/issues.

A scenario is done when every actor is a cast name or a plain-words role, every name carries its role in parentheses at first mention, every delegate's step names its principal, and every step that goes wrong is carried by a failure-mode name.
