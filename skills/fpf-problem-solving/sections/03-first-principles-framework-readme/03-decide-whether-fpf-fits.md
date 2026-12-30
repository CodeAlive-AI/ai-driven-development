## Decide Whether FPF Fits

Use FPF when more explicit distinctions or connections would help keep the work coherent. Typical signs:

- several teams, experts, tools, or AI agents share reasoning about the same work;
- the real-world test is slow, expensive, noisy, risky, or politically hard to repeat;
- different readers need different reports, dashboards, explanations, or decisions about the same underlying work;
- names, roles, responsibilities, options, evidence, or quality criteria are starting to blur;
- the team needs a current view of possible approaches, not just one recommendation;
- a decision is small enough to make now but important enough to leave a durable reason.

When the task is small, feedback is fast and cheap, the vocabulary is stable, the decision will not be reused or audited, and a quick answer is enough, use that answer directly. Use only the framework guidance the question needs.

People, organizations and technical agents can use FPF to keep reasoning understandable across work boundaries. Examples of users include:

- engineers and systems engineers working with complex products or operations;
- researchers building claims for inspection or reuse by others;
- platform and AI teams coordinating humans, models, tools, and approvals;
- safety, assurance, compliance, and regulatory leads who need visible evidence and responsibility boundaries;
- managers and product leaders comparing options, budgets, risks, and delivery promises without hiding trade-offs.

Examples of use include:

1. Human-only: use it as a writing and review discipline for meetings, notes, decisions, and technical documents.
2. Mixed team: use it to keep specialists, managers, safety leads, and AI assistants aligned around the same work.
3. AI-assisted: attach or index the specification, ask for plain-language project help first, and use pattern names only when they make the answer easier to check.
4. Suppose a catalogue owner commissions a provider to check entries. Who may accept them? Did the owner allow the provider to delegate acceptance? If so, did the provider actually authorize this service to accept these entries under the agreed rule? Check separately what evidence the service may use and can access. Establish who may resolve exceptions. Compare the service’s records of checks and acceptances with the owner’s record of what appeared in the catalogue.

An AI assistant can generate options quickly. What did it leave out? For example, a service that shows only offers whose names match the request can hide the very offer that would expose a flaw in this rule. See `F.18:4.3.2` for choosing which substitutions to examine. Who first proposed a test? Trace its earliest appearance in instructions, suggestions and dated drafts. Check what reached the author before they proposed it.

For any proposal, establish what you are comparing, what evidence still supports the answer, what remains uncertain, who may rely on it and who may act.

Core ideas in plain language:

- start with the work or question. Find what you are trying to understand or change. Where the way it is put together lets us treat it as a whole with parts and as a possible part of a larger whole, FPF calls it a holon (`A.1`).
- local teams may use local meanings; boundary-crossing work makes the translation relation explicit;
- the project object itself, its description, a dashboard about it, a decision about it, and the work done to change it are not the same;
- architecture is structure of that holon or project object in a context, not the diagram, document, approval, or plan about it;
- to develop a design, follow a need or difficulty in use back to what the parts must do together. Compare arrangements. Where a decision is yours to make, choose what to build. Follow an adopted design through construction into use to find out what to revise.
- to identify or devise a method, start from what someone needs during the work and at the end (`A.3.1 U.Method`). You may need to make, change, choose or control something, keep it working, establish a fact or derive a conclusion. Explain how to do it, when and why the method applies.
- to decide when a previous result suffices, when to apply a method again or how many uses could repay a new setup, inspect `C.19.2`; it tests the bounded application against the required result and guarantee. Use `C.39` when you still need to find or explain how to do the work, or `C.40` when usable material needs variation and examination. Use `C.18` for archive or front claims, and `C.11` when two or more eligible alternatives make a local choice current;
- when a clear engineering claim leads to an incorrect conclusion about action, identity, dependence, whether a relation obtains, responsibility or projection, inspect `A.7.1`; when current FPF uses produce incompatible consequences for the same receiving claim and scope, inspect `A.7.2`. The latter can expose an unresolved incompatibility rather than produce one reconciled answer;
- check what each result establishes for the question or intended change that prompted the work. If the project has agreed on a description of the problem (`C.22.2 ProblemCard`), use it when choosing a method, preparing and doing the work, interpreting the result and deciding whether to proceed, stop or return after a change (`E.18.1 P2W Problem-to-Work Carry-Through`). When several results must serve one decision, obtain the grounds for using them together from the practices that supply and use them. Return the supported conclusion to that decision.
- when relations or constraints change what can happen next, use `E.18.3`. Start with the continuation someone needs to judge. Identify what could make it possible, block it or leave it open. The proposed connection between two states can answer how a transition is designed. To check feasibility, try connecting the actions with the means and information available to each participant at the time. Check the applicable rules. To establish that the transition occurred, trace what actually passed between the participants or changed in the system. Seek a missing rule, link or observation where it could change the answer.

  Use A.22/E.18 qualification when the named use depends on the identity and qualification of the unfolding organization as an E.18.3 structure. Add a separate demonstrative-slice claim only if that use needs it. When no branch, connection or constraint affects the continuation question, an ordinary route description suffices.
- keep alternatives available until you can choose. Before letting a rejected design go, ask what else you might build from it. You may be able to reconsider the rejection from the record alone. Could the next developer also recover the design, change it and test the result? Find out while you can still secure the access and resources needed (C.40 §4.2).
- say what "better" means before optimizing or scoring;
- make trust depend on evidence, freshness, scope, and intended use;
- use an existing view that serves the intended readers, or develop distinct views when their tasks differ. When you issue one, check that the intended readers can obtain it and that it still says what the source claims about the same subject under the same conditions.
- when shortening or reorganising an explanation, check which claims and connections the reader can still recover. For a procedure, try doing the work in the order you tell it. Point out where the steps really must follow one another and where people can choose. If you group cases together, leave out a cause or remove a restriction, explain what someone can still establish from your account and when they need the source. Give grounds for any stronger conclusion.
- use mathematics or a formal model to discover a way to act, calculate a limit, prove a claim or check what a simpler account still lets you decide. For instance, two different advisers each offer four hours of help. That gives eight adviser-hours on offer. To promise someone eight hours of continuous cover, find out when each person can help. Show the shifts on the same clock and check for gaps and time needed for handover. Test what your model assumes against the work itself (`C.29`).
- build domain or local FPF-grounded frameworks as dependents of FPF Core, not as silent rewrites of the Core.
