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

**What should we do ourselves and what could we entrust to a colleague or an AI assistant?** A useful result today can change what we are able to do next time.

1. Where you do the work yourself, use writing and review to uncover a choice or a missing premise. What did you have to work out to prepare a decision, lead a meeting or write the instructions?
2. For a team, start with the result you need together. What must each specialist, manager, safety lead or assistant find out, decide and pass on? Can the recipient tell when to use it or ask for a change?
3. To use an AI assistant, give it access to the specification and the facts it may use. Ask for an answer in your working language. Which conclusions can you already check? What would you have to accept on its word? To practise a judgement yourself, ask the assistant to wait until you have tried.
4. If someone checks the work for you, establish who may accept it or handle an exception. Trace any delegation to the authority to grant it and the grant actually made for this work. Which evidence may each party use? Can they obtain it in time? Agreement with the checker’s findings leaves their authority to accept the work open.

**Before handing over the next part,** follow a correction you might need back to the first sign of trouble. Who would encounter it in the proposed arrangement? If the assistant filters the options, what could meet your need yet fail its test? For selection by name, see F.18 §4.3.2. Could anyone still discover the omission, change the rule and put the result right in time? Keep access to the necessary evidence or arrange another way to intervene ([C.32.MWA.TR](../09-part-c---kernel-extension-specifications/90-c-32-mwa-tr---choose-what-to-hand-over-and-keep-the-means-to.md)).

**Who should do the next job?** Which questions can you now recognise or answer yourself? Which did the assistant settle for you? Look for those choices in your own work with the help you will keep. To tell who first proposed a test, trace it through instructions, suggestions and dated drafts. Check what reached each contributor before they chose. Include any work you can now take on. Compare giving the assistant more of it with keeping the part where you need practice or might spot a new opportunity. Which arrangements can meet today’s commitments? What will each leave you able to do next time ([C.32.MWA.TR §4.6](../09-part-c---kernel-extension-specifications/90-c-32-mwa-tr---choose-what-to-hand-over-and-keep-the-means-to.md#c32mwatr46---use-what-the-division-of-work-has-changed), [C.46 §4.1](../09-part-c---kernel-extension-specifications/154-c-46---choose-and-revise-help-by-what-it-makes-possible.md#c4641---compare-what-you-can-still-do))?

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
- identify which choices must remain open and what it takes to keep them available together. Where you can choose what to retain, compare what each proposed set would let you do with what you could do without it. Weigh the gain against the cost of keeping the set available. Before letting a rejected design go, ask what else you might build from it. You may be able to reconsider the rejection from the record alone. Could the next developer also recover the design, change it and test the result? Find out while you can still secure the access and resources needed (C.40 §4.2).
- say what "better" means before optimizing or scoring;
- make trust depend on evidence, freshness, scope, and intended use;
- find what each reader needs to distinguish. Reuse or develop a view that serves them together where possible. Supply separate views where their needs call for different accounts. When you issue one, check that the intended readers can obtain it and that it still says what the source claims about the same subject under the same conditions.
- when shortening or reorganising an explanation, set the omitted material aside. Follow the reasoning as far as the last use that depends on it. Which steps could readers still take with their own preparation and the other sources available to them? Where you propose a procedure, work through it in that order. Explain which steps must follow one another and where readers can choose. If you group cases, leave out a cause or remove a restriction, show what still follows and where readers need the source. Give grounds for any stronger conclusion.
- use mathematics or a formal model to discover a way to act, calculate a limit, prove a claim or check what a simpler account would let you decide. For an application, which facts of the work justify each assumption? Change what the model leaves open while keeping its answer fixed. Could that change the conclusion, the grounds or what someone can do? If so, restore the distinction or obtain the missing result independently (`C.29` §4.1). When a program agrees with the formula, ask which choices the programmer supplied. Could both use the same mistaken conversion? Derive the expected result from the work itself. To extend a comparison, show why any violation within the claim would be detected (`C.29.3` §4.5). When turning a formula into instructions, ask which choices it leaves to the practitioner. If the reader needs to find a solution and the formula only tests one, show how to start the search and carry it through. Then read the instructions back. Do they let the practitioner make the choices the method requires (`C.47`)?
- build domain or local FPF-grounded frameworks as dependents of FPF Core, not as silent rewrites of the Core.
