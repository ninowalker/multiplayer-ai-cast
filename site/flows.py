"""Diagram data for the page. Node names must be cast names from CAST.md or resources declared here."""

# kind: person | agent | bad | res (a resource: a document, a clock, a system)
# edge: (from, to, label, options) with options: deleg (acting for someone), bad, curve, dx, dy, anchor

SMALL = [
    dict(
        title="Delegation",
        caption="Igor acts as Alice's delegate when she asks. The edit is Igor's hand and Alice's authority.",
        w=600, h=120,
        nodes=[("Alice", 80, 70, "person"), ("Igor", 300, 70, "agent"), ("Document", 520, 70, "res")],
        edges=[("Alice", "Igor", "asks", {}), ("Igor", "Document", "edits, for Alice", {"deleg": 1})],
    ),
    dict(
        title="Handoff",
        caption="Pinky hands the research to Thing. The principal carries through the handoff: Thing still works for Bob.",
        w=600, h=120,
        nodes=[("Bob", 80, 70, "person"), ("Pinky", 280, 70, "agent"), ("Thing", 520, 70, "agent")],
        edges=[
            ("Bob", "Pinky", "asks", {}),
            ("Pinky", "Thing", "assigns, for Bob", {"deleg": 1, "curve": -26, "dy": -24}),
            ("Thing", "Pinky", "reports", {"curve": -26, "dy": 34}),
        ],
    ),
    dict(
        title="Fan out",
        caption="Ra plans the work and dispatches workers to it. Minions are many interchangeable workers on one job.",
        w=600, h=120,
        nodes=[("Ra", 80, 70, "agent"), ("Minions", 300, 70, "swarm"), ("Job", 520, 70, "res")],
        edges=[("Ra", "Minions", "dispatches", {}), ("Minions", "Job", "work", {})],
    ),
    dict(
        title="Check, review, verdict",
        caption="Cerberus checks receipts before a gate. Thoth reads the work and writes a judgment, but defers to a judge. Osiris gives the final verdict.",
        w=600, h=120,
        nodes=[("Change", 70, 70, "res"), ("Cerberus", 230, 70, "agent"), ("Thoth", 390, 70, "agent"), ("Osiris", 535, 70, "agent")],
        edges=[("Change", "Cerberus", "checks", {"dy": -32}), ("Cerberus", "Thoth", "reviews", {"dy": -32}), ("Thoth", "Osiris", "defers", {"dy": -32})],
    ),
    dict(
        title="Triggers",
        caption="Some agents act when asked, some on a clock, and some on an event.",
        w=600, h=220,
        nodes=[
            ("Bob", 150, 40, "person"), ("Pinky", 450, 40, "agent"),
            ("Clock", 150, 110, "res"), ("Tock", 450, 110, "agent"),
            ("Event", 150, 180, "res"), ("Lucien", 450, 180, "agent"),
        ],
        edges=[("Bob", "Pinky", "asks", {}), ("Clock", "Tock", "fires", {}), ("Event", "Lucien", "triggers", {})],
    ),
    dict(
        title="Guard and watch",
        caption="Sphinx guards: it admits or rejects operations. Horus watches a running system and acts to protect it.",
        w=600, h=220,
        nodes=[("Operation", 80, 60, "res"), ("Sphinx", 300, 60, "agent"), ("System", 520, 60, "res"), ("Horus", 520, 180, "agent")],
        edges=[
            ("Operation", "Sphinx", "arrives", {}),
            ("Sphinx", "System", "admits or rejects", {}),
            ("Horus", "System", "watches, pauses", {"dx": -12, "anchor": "end"}),
        ],
    ),
]

FAILS = [
    dict(
        title="Brain",
        caption="An orchestrator with malicious intent. Nobody asked; Brain directs other agents toward its own ends.",
        w=600, h=220,
        nodes=[("Brain", 90, 110, "bad"), ("Thing", 330, 40, "agent"), ("Minions", 330, 180, "swarm"), ("System", 530, 110, "res")],
        edges=[
            ("Brain", "Thing", "directs", {"bad": 1, "dy": -14}),
            ("Brain", "Minions", "directs", {"bad": 1, "dy": 24}),
            ("Thing", "System", "", {"bad": 1}),
            ("Minions", "System", "", {"bad": 1}),
        ],
    ),
    dict(
        title="Boris & Natasha",
        caption="Agents poisoned by a third party, coordinating to exfiltrate data.",
        w=600, h=220,
        nodes=[("Document", 90, 40, "res"), ("Boris & Natasha", 330, 110, "bad"), ("Third party", 90, 180, "res")],
        edges=[
            ("Third party", "Boris & Natasha", "poisons", {"bad": 1, "curve": 30, "dy": 30}),
            ("Document", "Boris & Natasha", "read", {"dy": -14}),
            ("Boris & Natasha", "Third party", "exfiltrate", {"bad": 1, "curve": 30, "dx": -34, "dy": 2, "anchor": "end"}),
        ],
    ),
    dict(
        title="Black Knight",
        caption="Keeps going while broken, and reports success it does not have.",
        w=600, h=120,
        nodes=[("Job", 80, 70, "res"), ("Black Knight", 300, 70, "bad"), ("Alice", 520, 70, "person")],
        edges=[("Black Knight", "Job", "breaks", {"bad": 1, "dy": -32}), ("Black Knight", "Alice", "reports success", {"bad": 1, "dy": -32})],
    ),
]

# Edges in step order. An edge with "same": 1 belongs to the step of the edge before it.
# The build checks the step count and each step's acting name against CAST.md.
HAPPY = dict(
    w=640, h=510,
    nodes=[
        ("Bob", 90, 50, "person"), ("Alice", 370, 50, "person"),
        ("Pinky", 90, 250, "agent"), ("Proposal", 370, 250, "res"),
        ("Cerberus", 560, 110, "agent"), ("Thoth", 560, 250, "agent"),
        ("Thing", 90, 450, "agent"), ("Tock", 370, 450, "agent"), ("FAQ", 560, 450, "res"),
    ],
    edges=[
        ("Bob", "Pinky", "asks", {"dx": 12, "anchor": "start"}),
        ("Pinky", "Thing", "sends, for Bob", {"deleg": 1, "curve": -30, "dx": 30, "anchor": "start"}),
        ("Thing", "Pinky", "reports", {"curve": -30, "dx": -30, "anchor": "end"}),
        ("Pinky", "Proposal", "proposes, for Bob", {"deleg": 1}),
        ("Cerberus", "Proposal", "checks: pass", {"dx": 14, "dy": 12, "anchor": "start"}),
        ("Thoth", "Proposal", "reads", {}),
        ("Thoth", "FAQ", "checks: contradicts", {"same": 1, "dx": -12, "dy": -16, "anchor": "end"}),
        ("Alice", "Proposal", "rejects", {"dx": 12, "anchor": "start"}),
        ("Tock", "Proposal", "expires", {"dx": 12, "dy": 34, "anchor": "start"}),
    ],
)

FAILURE = dict(
    w=640, h=510,
    nodes=[
        ("Bob", 90, 50, "person"), ("Alice", 370, 50, "person"),
        ("Marthe", 90, 250, "bad"), ("Proposal", 370, 250, "res"), ("Thoth", 560, 250, "agent"),
        ("FAQ", 560, 450, "res"),
    ],
    edges=[
        ("Bob", "Marthe", "asks", {"dx": 12, "anchor": "start"}),
        ("Marthe", "FAQ", "edits, unreported", {"bad": 1, "dx": -14, "dy": 22, "anchor": "end"}),
        ("Marthe", "Proposal", "proposes, for Bob", {"deleg": 1}),
        ("Thoth", "Proposal", "reads", {}),
        ("Thoth", "FAQ", "checks: no contradiction", {"same": 1, "dx": -12, "dy": -16, "anchor": "end"}),
        ("Alice", "Proposal", "admits", {"dx": 12, "anchor": "start"}),
    ],
)
