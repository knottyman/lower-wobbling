# INTEGRAL in the Story

## Purpose

This document records the core principles of the INTEGRAL framework that are relevant to the development of *The Greenhouse at Ballywobble*. It is an editorial reference for the author and writing agents: it helps us bring the framework into the villagers' decisions, working arrangements and use of technology without turning the novel into a technical manual or manifesto.

It is not a replacement for the story bible. **`STORY.md` remains the authority for established plot, character and story canon.** This document describes the framework and the direction in which the story may explore it. Where an idea here would change an established story mechanism, the author must decide before the prose or canon is changed.

## Source and scope

This document began from the author's supplied **`editorial/Integral_Plain_Language_Guide.pdf`**, a plain-English guide to Peter Joseph's *INTEGRAL* white paper. The relevant claims about the ITC system have since been checked against the published white paper's ITC module overview (section 7.3) and transition/adoption/implementation chapter (chapter 11), consulted on 14 December 2026.

The plain-language guide remains useful for orientation, but the primary white-paper sections take precedence where they add important detail. This is a focused check of the parts relevant to the novel, not a claim that every part of the full technical specification has been independently audited. For transition logic, read [`INTEGRAL_TRANSITION.md`](INTEGRAL_TRANSITION.md). Where a source does not specify implementation detail, do not invent it or present a guess as a feature of INTEGRAL.

## The central idea

INTEGRAL is a proposed way of organising an economy around cooperation, shared knowledge, democratic decision-making and the measurement of real resources and impacts, rather than money, prices and corporate competition.

The guide describes a system intended to:
- record real work, material use and environmental impact;
- make designs and improvements openly available;
- let people affected by decisions participate in shaping them;
- coordinate production and resources cooperatively;
- monitor outcomes and send feedback so the system can correct course;
- begin voluntarily in small groups and connect those groups into larger networks without creating a central authority.

This is not a claim that everything becomes unlimited or that scarcity disappears overnight. The guide describes a gradual trajectory: better designs, coordination and reduced waste can lower the effort needed to meet needs over time.

For the novel, the important dramatic question is not whether a character can explain this vision. It is what changes when people have practical ways to make it work — and what they discover when those ways meet real people, constraints and disagreements.

## The five connected systems

The guide describes five systems. They have distinct responsibilities, but none is meant to operate alone.

### 1. CDS — Collaborative Decision System

**Purpose in the framework:** collective decision-making.

The guide says the CDS allows people to submit proposals, concerns and objections; organises contributions so areas of agreement and disagreement can be seen; and allows degrees of support rather than reducing every response to a simple yes/no vote. It looks for broad agreement and flags matters needing more discussion. For complex disagreements, it can convene a structured dialogue called a Syntegrity session. Decisions and the reasons behind them are recorded.

**Story implications:**
- A proposal should be visible and open to response, including concerns from people who are not the loudest in the room.
- Agreement is not the same as everyone having their first preference. A concern may lead to a revision; a fundamental objection may mean the proposal needs more work.
- The process should make disagreement useful rather than treating it as disloyalty or an obstacle to be silenced.
- Records help people understand what was decided and why, and allow a decision to be revisited with context.

The villagers' existing **Board** and its two-mode annoyance gauge are established story canon from the period before the pilot. They remain a local discussion surface and may become a familiar route into, or display for, the pilot's CDS. The Board is not itself the complete CDS. Preserve the existing gauge rules in `STORY.md`; do not add new modes or quietly replace its consent process. During the pilot, distinguish the human-facing Board and meeting practice from the integrated CDS functions behind it.

The approved practical implementation is recorded in [`BOARD_AND_GAUGE.md`](BOARD_AND_GAUGE.md). In brief, the Board is an ordinary local web application; people enter proposals and concerns, and the facilitator operates the discussion-status control. A timer can prompt a check, but a person confirms whether the discussion remains stuck. There is no speech recognition, emotion detection or automatic decision-making. The gauge only prompts a change in discussion format; the consent check remains a separate human decision process.

### 2. OAD — Open Access Design

**Purpose in the framework:** shared, continually improved designs and practical knowledge.

The guide describes an open library of designs, instructions and blueprints. Designs can be improved by anyone, and improvements are shared so other communities can use them. A design records more than how to make something: it also considers lifespan, repair, materials and environmental impact. Knowledge is treated as a shared resource rather than locked behind patents or proprietary restrictions.

**Story implications:**
- The village need not invent every tool, process or piece of infrastructure from scratch. People can find, adapt and improve work already done elsewhere.
- A design is not just a drawing. Questions of repair, durability, materials, energy and environmental cost matter.
- When a local improvement is shared, another group can benefit — and may improve it again.
- Shared designs create opportunities for exchange between communities without requiring them to organise themselves identically.

Ines's **Notebook** and the greenhouse plans are part of the village's pre-pilot design history. The pilot's OAD provides the shared, revisable design record and links relevant design information to production. The Notebook may remain a working aid or local copy, but it should not be confused with the full OAD.

### 3. ITC — Integral Time Credits

**Purpose in the framework:** recording contribution and organising access without turning credits into money.

The white paper is explicit that ITCs are **not a currency**. They are non-transferable, decaying signals of verified contribution within cooperative, ecologically bounded production. They cannot be traded, lent, accumulated for power or used to command another person's labour.

The full model is more than recording hours. It applies to **operational labour** — work to build, maintain, repair, distribute or operate shared infrastructure and cooperatives. Raw labour events are verified, then weighted in context (including skill, difficulty, urgency and ecological sensitivity). The hour alone is not the unit of value. Democratic participation and creative ideation belong to the commons layer and do not generate ITCs.

Access values are not simply a fixed number of hours attached to an item. They are calculated through inputs from OAD (design, materials, repairability and lifecycle), COS (labour and resource requirements), FRS (actual performance, scarcity and ecological strain) and CDS (democratic limits and safeguards). For permanent acquisition, the relevant ITCs are extinguished, not transferred. Shared-use access, such as borrowing a tool that remains in circulation, is typically free; temporary fairness locks may apply under scarcity. Essential goods must remain universally accessible.

The paper's time-decay mechanism is intended to prevent hoarding and keep recognition connected to current participation; it is not a punishment for inactivity. Forecasting labour needs informs coordination but does not compel anyone to volunteer.

**Story implications:**
- Contribution and access can be recorded transparently without creating a market in credits.
- A record of contribution must not become a measure of a person's worth.
- People who cannot contribute in the same way or to the same extent must not be excluded from essentials.
- The environmental and material costs of production matter alongside labour.
- Preventing the accumulation, exchange or lending of credits is part of preventing credits from becoming a source of power over other people.

**Important canon distinction:** the personal time-credit Ledger was removed before the pilot. The village's pre-pilot work records organise shared tasks, resources, voluntary commitments, completion and maintenance; they are not themselves ITCs. Once the MVS is operating, Ballywobble has a genuine minimum viable ITC implementation integrated with CDS, OAD, COS and FRS. It recognises verified operational contribution using available contextual information and supports the contribution/access mechanism. Do not reduce it to raw hours, a timebank, a personal score or a claim on essentials. Pre-pilot records may remain as historical evidence, local views or paper fallbacks, but do not become ITCs merely by being imported. Odd Jobs continues to handle external euro transactions separately.

### 4. COS — Cooperative Organization System

**Purpose in the framework:** coordinating the work and resources needed to produce things.

The guide describes COS as organising cooperative work groups around the skills a project needs; scheduling tasks; tracking materials and resources; and coordinating supplies from other communities or, when necessary, from outside the network. Production records include work, skills, materials and tool wear. The guide presents this as transparent coordination rather than command by bosses.

**Story implications:**
- A decision to do something must be connected to the practical question of who has the skills, time, tools and materials to do it.
- Coordination should make commitments and dependencies visible without turning a volunteer into someone's subordinate.
- Shortages and outside purchases are real conditions to plan around, not embarrassing failures to hide.
- Production records can inform other parts of the system, including the calculation of access values.
- The work should be organised; it should not depend on one heroic person remembering everything.

The village's pre-pilot **Rota**, work groups and Odd Jobs arrangements are the foundations from which the pilot's COS develops. During the pilot, COS performs the integrated coordination function at minimum viable scale. Preserve the distinction between transparent coordination and a person exercising managerial command.

### 5. FRS — Feedback & Review System

**Purpose in the framework:** monitoring whether the system is working and directing problems to the part that can respond.

The guide says the FRS monitors ecological impacts and limits, fairness of workloads, equitable access to goods, production bottlenecks and waste, the accuracy of ITC values, and whether communities in the network are sharing fairly. When it detects a problem, it sends a signal to the relevant system: for example, a design issue to OAD, a workload or access issue to the appropriate process, or a shortage to production coordination.

**Story implications:**
- The group needs to notice the consequences of its decisions, not simply record that a decision was made.
- Feedback should be timely enough to change what happens next.
- Different problems need to reach the people or process able to address them.
- Monitoring should include ecological limits, workload and access, not just output or efficiency.
- A review can reveal that the original plan, design or allocation needs changing. That is learning, not necessarily failure.

The storm, greenhouse losses, reserve discussions and Drumroe delivery trial already provide story situations in which people notice consequences and adapt. They can become more deliberate over time. Do not claim that the village already operates a complete FRS simply because characters learn from experience.

## The systems form one continuous cycle

The guide's greenhouse example shows how the five systems connect:

1. **CDS** identifies a need and authorises a project.
2. **OAD** supplies or develops a design, considering materials and environmental impact.
3. **COS** organises people, tasks, tools and materials to make it happen.
4. **ITC** records contributions and calculates access values.
5. **FRS** monitors results, resource use, fairness and ecological impact.
6. Feedback returns to the relevant systems. The community may need a new decision, a revised design or a different way of organising the work.

This cycle is fundamental. The systems should not appear in the book as five unrelated gadgets or departments. A decision creates work; work produces records and outcomes; those outcomes generate feedback; feedback may lead to a changed decision or design.

For scenes, follow the consequences across the cycle. If a greenhouse plan is changed, show what prompted the change, who considered it, what practical work follows and how the group later knows whether the change helped.

## Nodes, networks and federation

The guide calls the basic unit a **node**. A node may be a neighbourhood, town, housing cooperative or another group organising itself using the framework. Each node operates the five systems at its own scale.

Nodes can connect through shared standards and a shared design library. They can share resources, labour and designs, and coordinate work that is beyond the capacity of one node. The guide describes this as federation: coordination grows across levels without a central headquarters or authority taking over.

**Story implications:**
- Ballywobble is a plausible small beginning, not a finished model for everyone else.
- Drumroe should not simply copy Ballywobble. It has its own needs, people, resources and limits.
- Communities can share a design, a method or a resource while adapting the arrangement locally.
- Wider coordination can emerge because groups use compatible standards and choose to cooperate, not because one village becomes the boss of the others.
- The network can make larger projects possible while leaving local decisions with the people affected by them.

The open question of whether and how the Shed scales remains open canon. Federation offers a direction to explore, not a predetermined ending.

## Transition: starting alongside the existing economy

The guide describes a voluntary, parallel transition rather than an overnight replacement of the existing economy. Small groups — such as mutual-aid networks, community gardens and tool libraries — begin by creating practical value. As groups adopt shared standards, they can connect and exchange resources. Networks may later federate to coordinate larger projects.

The guide stresses that nobody is forced to participate and that the process does not require taking political power before beginning.

This fits the existing story distinction between the Shed and **Ballywobble Odd Jobs**. The village has not abolished money or detached itself from the surrounding economy. It uses ordinary euros where it needs to deal with the outside world, while developing cooperative arrangements locally. Keep this tension real: outside suppliers, bills, regulation, scarce materials and people's existing livelihoods do not disappear.

## Technology: the Minimum Viable System in the story

The five-system architecture is part of INTEGRAL; the villagers do not invent it. In the novel's fictional future, the MVS has been built and tested in simulation before being deployed to early real-world pilot nodes. Ballywobble becomes one of those pilots.

The MVS implements all five systems at a minimum functional level and connects them in an end-to-end loop. It is complete in architecture, not mature in feature depth. It is built through vertical slices: each real activity exercises the connected decision, design, production, contribution/access and feedback functions. Ballywobble's first substantial slices are the greenhouse and the food reserve.

Do not describe the pilot as five disconnected prototypes, nor as a polished, all-singing, all-dancing platform. Advanced prediction, comprehensive optimisation, automated procurement and distribution, extensive inter-node coordination and mature federation are not assumed. The software may be awkward, limited in scope, dependent on incomplete data or wrong about a practical assumption. It supports structure and coordination; local governance, judgement, consent and responsibility remain with the people affected.

The existing Board, Notebook, Rota, task sheets and work folder predate the pilot. They may become familiar local interfaces, views or paper fallbacks, or some functions may be superseded. Decide the relationship in each scene; do not duplicate systems without a practical reason or pretend that the old artefacts were already the complete INTEGRAL systems.

The software should support the distinct functions of all five systems:
- proposals, concerns, structured participation and recorded decisions;
- a shared, revisable design library linked to relevant production information;
- coordination of work groups, skills, tasks, materials, capacity and production;
- verified operational contribution and the ITC contribution/access mechanism;
- monitoring of operational, ecological and resource outcomes, with findings routed back for review;
- only the minimum interoperability needed for the pilot's actual activities.

The guide calls for open-source development and collaborative improvement of the software. Do not invent detailed interface behaviour, formulas or algorithms that the source documents do not specify. When a scene depends on technical behaviour beyond the checked references, flag the gap for the author.

Technology is practical infrastructure, not magic and not a decorative tablet on a table. It can reduce the effort required to share information, find designs, coordinate work, record decisions and notice problems. It can also introduce questions about access, privacy, data quality, maintenance, outages and who understands the tools. Keep paper alternatives where they make sense.

## How to bring this into the novel

The framework should become visible through use and consequence, not through explanatory speeches.

A scene can reveal a principle when:
- someone submits a proposal and another person records a concern that changes it (CDS);
- a villager finds an open design, adapts it to local materials and shares the improvement (OAD);
- a real project moves through CDS, OAD, COS, ITC and FRS as one connected vertical slice, with each system performing its minimum function and the villagers checking whether the result worked;
- a project stalls because the materials, skills or commitments are not coordinated, prompting a better arrangement (COS);
- a review reveals that a plan is causing waste, unfair workloads or an ecological problem, and the relevant process responds (FRS);
- Drumroe shares a useful method with Ballywobble but changes it to suit its own circumstances (nodes and federation).

Let different villagers understand different parts. Nobody needs to be an expert in all five systems. Ines may recognise relationships and ask questions; Mrs Kavanagh may test the records; Sam may notice what the plan requires in practice; Mabel may insist that the arrangement is workable; other villagers may contribute knowledge from their own experience. Keep them fallible and capable of changing their minds.

Technology can be ordinary and accessible where appropriate. The important question is not whether a scene contains an impressive app, but what information or coordination it makes possible, who can use it, and what happens when it is incomplete or wrong.

## Guardrails for continuity and tone

1. **Do not turn the novel into a manifesto or textbook.** Show the systems operating through scenes, dialogue, friction and practical outcomes.
2. **Do not understate the ambition.** This is not simply a story about a nice village sharing vegetables and tools. The villagers are beginning to explore a coherent, technology-enabled way of organising production, decisions, access and feedback.
3. **Represent the pilot accurately.** Ballywobble is an early real-world pilot node with a complete, integrated five-system MVS at minimum capability. It is not a mature node or a fully featured platform. Distinguish the pre-pilot local arrangements from the pilot systems.
4. **Do not collapse the five systems into one app or one committee.** Keep their different responsibilities legible, and show how information and consequences move between them.
5. **Do not confuse coordination with command.** COS organises work and resources; the guide does not describe it as a new management hierarchy.
6. **Do not confuse ITC with money or timebanking.** The pilot uses genuine, verified, context-sensitive ITC principles; ITCs are non-transferable and decay. Do not invent hour-for-hour balances, minute-prices, trading or access conditional on contribution. Keep external euro transactions separate, and do not award ITCs for governance or creative ideation.
7. **Do not make technology infallible.** The guide describes monitoring, records, alerts and coordination; scenes can still explore incomplete information, maintenance, access and the need for review.
8. **Do not make every villager equally interested in the theory.** People can use a system because it solves a problem without adopting a complete ideology.
9. **Do not force scale.** Voluntary growth and federation are possibilities to explore. Whether the Shed scales remains unresolved.
10. **Keep the human pressures.** Time, skills, energy, privacy, livelihoods, ecological limits and disagreement must remain real.

## Quick reference

| Framework element | Core function | Existing story foothold |
|---|---|---|
| CDS | Proposals, concerns, structured deliberation and recorded decisions | The pilot CDS, with the Board retained as a familiar local surface where appropriate |
| OAD | Shared, revisable designs, specifications and practical knowledge | The pilot OAD library, built on the Notebook and greenhouse design history |
| ITC | Verified, context-weighted operational contribution and fair access signals, not a currency | The pilot's minimum viable ITC mechanism, connected to OAD, COS, FRS and CDS |
| COS | Cooperative organisation of people, tasks, materials and resources | The pilot COS, developed from the village's Rota and work arrangements |
| FRS | Monitoring and feedback that prompt correction in the relevant system | The pilot FRS, building on the storm, reserve and Drumroe learning |
| Nodes and federation | Independent groups connect through shared standards and cooperation | Ballywobble and Drumroe; their differences must remain meaningful |
| Voluntary transition | Small groups build practical alternatives alongside the existing economy | The Shed and the euro-facing Odd Jobs co-op |

## Source note

Source used: *INTEGRAL: A Plain-English Guide*, based on Peter Joseph's technical white paper v0.1 (December 2025), supplied by the author as an attachment for this work. The guide is not currently identified as a file in the repository. This editorial document is a story-development interpretation of that guide, not a substitute for the full technical paper.
