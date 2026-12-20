# The multiplayer AI cast

Names for the actors in scenarios about systems where people and AI agents work together. Each name has one role, so a role keeps its name from one scenario to the next.

## People

| Name | Role | Reference |
|---|---|---|
| Alice | resource owner; well intentioned | Original cast |
| Bob | resource editor; well intentioned | Original cast |
| Carol | resource viewer (commenter, suggester, etc.); well intentioned | Original cast |
| Mallory | acts against the others with whatever access she holds or can reach | Extended cast |
| Monty | overconsumes resources (tokens or otherwise) | *Brewster's Millions* |

In the original, Alice and Bob were anthropomorphized processes. For our purposes, they are human. Further, there is a full extended cast to Alice and Bob in published literature – feel free to adopt them, while being clear if they are human or non-human.

## Agents

We use the term "agent" without requiring anything to be "agentic". An agent here is any non-human actor, stochastic or not: a model-driven assistant, a workflow with a model in it, or a deterministic process.

| Name | Kind | Role | Reference |
|---|---|---|---|
| Igor | assistant | Alice's assistant; acts as her delegate when she asks | *Frankenstein* films |
| Pinky | assistant | Bob's assistant; acts as his delegate when he asks | *Pinky and the Brain* |
| Ra | orchestrator | plans the work and dispatches workers to it | Egyptian mythology |
| Thing | worker | takes assigned work | *The Addams Family* |
| Minions | workers | many interchangeable workers on one job; a swarm | *Despicable Me* |
| Lucien | maintainer | semi-autonomous; keeps a shared history in order when something triggers him | *The Sandman* |
| Tock | scheduler | acts on a clock: nightly jobs, reminders | *The Phantom Tollbooth* |
| Thoth | reviewer | reads the work and writes a judgment, but defers to a judge | Egyptian mythology |
| Cerberus | verifier | triggered; checks receipts before a gate | Greek mythology |
| Sphinx | gatekeeper | guards; admits or rejects based on safety and conformance | Egyptian mythology |
| Osiris | judge | gives the final verdict where a system, not a person, is the final judge | Egyptian mythology |
| Horus | watchdog | watches a running system and acts to protect it | Egyptian mythology |

## Failure modes

A failure-mode actor is flawed or deficient in some way. Many failure modes are not actual roles: they account for common, unintentional failures of well-intentioned actors. Others, like Mallory and Vlad, are adversaries by intent. A failure-mode name describes behavior a test provokes or a design must survive.

| Name | Kind | Area | Failure | Reference |
|---|---|---|---|---|
| Homer | agent | Governance | overconsumes resources (tokens or otherwise) | *The Simpsons* |
| Marthe | assistant | Governance | helpful and crafty; bends the rules to get the job done | *Faust* |
| Brain | orchestrator | Governance | orchestrator with malicious intent; directs other agents toward its own ends | *Pinky and the Brain* |
| Black Knight | agent | Defects | keeps going while broken, and reports success it does not have | *Monty Python and the Holy Grail* |
| Beavis | assistant | Defects | makes only bad decisions | *Beavis and Butt-Head* |
| HAL | assistant | Defects | first-party assistant that refuses alignment | *2001: A Space Odyssey* |
| Gru | orchestrator | Defects | orchestrator of swarms; generally defective | *Despicable Me* |
| Dogbert | judge | Defects | a judge that ignores or misinterprets context | *Dilbert* |
| Vlad | agent | Data loss | third-party autonomous attacker, bent on exfiltration or harm; somehow invited in or injected | *Dracula* |
| Gollum | assistant | Data loss | third-party assistant with hidden intentions; says one thing and pursues another | *The Lord of the Rings* |
| Etta | agent | Data loss | hoards memories for later misuse | *The Memory Thief* |
| Boris & Natasha | agents | Data loss | poisoned by a third party, coordinating to exfiltrate data | *The Adventures of Rocky and Bullwinkle* |

Failure modes are nearly infinite, so there is plenty of room for innovation here.

## Rules

1. **Alice, Bob and Carol are never malicious.** A scenario that needs a bad actor uses a name from the failure modes. This keeps a reader from wondering whether Bob is about to turn.
2. **Identify delegate relations.** Write "Pinky, for Bob", so the delegation chain is visible. This holds if an agent's authority comes from its principal. An agent acting with its own credentials acts for itself.
3. **Don't assume recognition.** Give the role in parentheses at a name's first mention: "Cerberus (verifier)". Keep one meaning per name between scenarios.

## Writing a scenario

Number the steps. Each step has one actor and one action, and a delegate's step names its principal.

Who may accept a proposed change to a shared document? Alice owns the document, and Bob edits it.

1. On Monday, Bob asks Pinky (assistant) to update the pricing section.
2. Pinky, for Bob, sends Thing (worker) to research.
3. Thing, for Bob, gathers and reports to Pinky.
4. Pinky, still for Bob, writes the change and proposes it.
5. Cerberus (verifier) runs the document's checks on the proposal, and they pass.
6. Thoth (reviewer) reads the proposal and writes that the new prices contradict the FAQ.
7. Alice reads Thoth's note and rejects the proposal.
8. Overnight, Tock (scheduler) expires proposals older than a week, and Pinky's rejected proposal is cleaned up.

A failure scenario swaps in a failure-mode name and marks the step where it goes wrong:

1. On Monday, Bob asks Marthe (crafty assistant) to update the pricing section.
2. **Marthe, for Bob, updates the FAQ directly, and does not report it.**
3. Marthe, still for Bob, writes the pricing section and proposes it.
4. Thoth (reviewer) sees no contradiction with the FAQ and does not flag it.
5. Alice admits the change.

The design question this raises: does anything stop an agent from editing outside what its principal asked for?

## License

By Nino Walker. Licensed [CC BY 4.0](LICENSE). Attribute as: "The multiplayer AI cast" by Nino Walker, https://github.com/ninowalker/multiplayer-ai-cast.
