export const meta = {
  name: 'quint-bug-hunt',
  description: 'EXPENSIVE, runs for hours: hunt for correctness bugs with Quint, rules, model, attack and verdict by separate agents. Two components took 7 agents, 3 hours and 0.5 million output tokens',
  whenToUse: 'Only when the user asked for a hunt, was told what it costs, and said yes to that',
  phases: [
    { title: 'Scout', detail: 'rules with sources, components, suspicions from reading' },
    { title: 'Model', detail: 'one model per component that accepts histories recorded from the code' },
    { title: 'Attack', detail: 'check the rules, reproduce candidates on the real code' },
    { title: 'Judge', detail: 'a fresh agent reruns and tries to refute each finding' },
  ],
}

// Roles, files and statuses are described in references/bug-hunt.md and references/hunt-roles.md.
// This script only fixes who starts when and what each one is told, so another harness can do the
// same by hand from those two pages.

const input = typeof args === 'string' ? JSON.parse(args) : (args ?? {})
for (const name of ['skill', 'repo', 'out', 'target', 'limits']) {
  if (!input[name]) throw new Error(`args.${name} is required, see references/bug-hunt.md section 7`)
}
const { skill, repo, out, target, limits } = input
const whole = (name, fallback, least) => {
  const value = input[name] ?? fallback
  if (!Number.isInteger(value) || value < least) throw new Error(`args.${name} must be a whole number from ${least}`)
  return value
}
const wanted = whole('components', 2, 1) // how much is hunted: sets the cost
const lanes = whole('parallel', 2, 1) // components at once, one agent each: sets the time, not the cost
const heavy = whole('heavy', 1, 0) // checker and test commands at once on this machine; 0: the limits say how

// Measured once, December 2026, two components: scout 41 thousand output tokens and 7 minutes, then
// 226 thousand and 2.7 hours for a component. Take it as an order of magnitude.
const warning = `A hunt of ${wanted} component${wanted === 1 ? '' : 's'} starts ${1 + 3 * wanted} agents, runs for about ${Math.ceil(2.7 * Math.ceil(wanted / lanes))} hours, `
  + `and writes about ${((41 + 226 * wanted) / 1000).toFixed(1)} million output tokens, besides far more tokens read from cache. `
  + 'On a subscription this uses up a visible part of the limits; with an API key it is paid for. Based on one trial: the real figure can be twice as high.'
if (input.agreed !== true) {
  throw new Error(`NOT STARTED. Show the user this warning and ask: "${warning}" Start again with args.agreed: true only after the user answers yes to it. An earlier request to hunt is not that answer.`)
}
log(warning)

const brief = (role) => `You are the ${role} of a bug hunt with formal models.
Your instructions: ${skill}/references/hunt-roles.md, "For everyone" and "${role}". Read them first, then ${skill}/references/bug-hunt.md.
Skill folder: ${skill}
Repository (product code is read-only): ${repo}
Hunt folder, the only place besides allowed test files where you write: ${out}
Target: ${target}
Limits, they win over the skill: ${limits}
${heavy ? `Other agents of this hunt may share this machine. Start every checker run and every test run as
node ${skill}/scripts/slots.mjs --name ${out} --slots ${heavy} -- <command>
It waits for a free slot. Put one command behind it, not a whole session.` : 'The limits say how checker and test runs are shared between agents; nothing else queues them.'}`

const text = { type: 'string' }
const list = { type: 'array', items: text }
const record = (properties) => ({ type: 'object', properties, required: Object.keys(properties), additionalProperties: false })

const SCOUT = record({
  components: { type: 'array', items: record({ folder: { ...text, description: 'folder name inside the hunt folder' }, summary: text, why: text }) },
  ruleCount: { type: 'integer' },
  leftOut: list,
})
const MODEL = record({
  ready: { type: 'boolean', description: 'intact histories accepted and damaged copies refused' },
  historiesAccepted: { type: 'integer' },
  damagedRefused: { type: 'integer' },
  damagedAccepted: { type: 'integer' },
  actionsTotal: { type: 'integer' },
  actionsNotUsedByHistories: list,
  repairs: { ...list, description: 'what the histories forced to change in the model' },
  problems: list,
})
const STATUS = ['confirmed', 'reproduced, awaiting review', 'candidate', 'not reproduced', 'ruled out']
const FINDING = record({
  id: text,
  title: { ...text, description: 'what a user would notice, one sentence' },
  schedule: text,
  rule: text,
  anchor: { ...text, description: 'path and symbol' },
  firstSeenBy: { enum: ['reading', 'modelling', 'checker'] },
  status: { enum: STATUS },
  test: { ...text, description: 'path and command, or why there is none' },
  evidence: { ...text, description: 'the output line' },
})
const ATTACK = record({
  findings: { type: 'array', items: FINDING },
  checkerRuns: { type: 'integer' },
  held: { ...list, description: 'rules that held, with bounds and whether the exploration was complete' },
  open: list,
})
const VERDICT = record({
  findings: { type: 'array', items: FINDING },
  objections: list,
  notEstablished: list,
})

phase('Scout')
const scout = await agent(`${brief('Scout')}
Choose exactly ${wanted} component${wanted === 1 ? '' : 's'}, or fewer if the target has fewer, most promising first.`,
{ label: 'scout', schema: SCOUT })
if (!scout?.components.length) return { error: 'the scout returned no component', scout }
const components = scout.components.slice(0, wanted)
if (scout.components.length > components.length) log(`Not hunted: ${scout.components.slice(wanted).map((c) => c.folder).join(', ')}`)
log(`${scout.ruleCount} rules; components: ${components.map((c) => c.folder).join(', ')}`)

async function hunt(component) {
  const { folder } = component
  const about = `${folder}. ${component.summary}`

  const model = await agent(`${brief('Modeller')}
Your component: ${about}`,
  { label: `model:${folder}`, phase: 'Model', schema: MODEL })
  if (!model?.ready) log(`${folder}: the model was not shown to follow the code`)

  const attack = await agent(`${brief('Hunter')}
Your component: ${about}
The modeller reported: ${JSON.stringify(model ?? 'nothing, it stopped early; use what is in the folder')}
${model?.ready ? '' : 'The model was NOT shown to follow the code. Finish that first if it is close; otherwise report what the model says as "candidate" at most, and work on the suspicions from reading.'}`,
  { label: `attack:${folder}`, phase: 'Attack', schema: ATTACK })
  if (!attack) return { folder, model, findings: [], judged: false, open: ['the hunter stopped early; see the folder'] }

  const verdict = await agent(`${brief('Judge')}
Component: ${about}
Judge every finding in ${out}/${folder}/findings.md, write your verdict there under each, and return all of them with your status. The hunter's list: ${attack.findings.map((f) => f.id).join(', ') || 'none; do step 6 only'}.`,
  { label: `judge:${folder}`, phase: 'Judge', schema: VERDICT })
  // A finding the judge did not return is unreviewed, not refuted.
  const judged = new Map((verdict?.findings ?? []).map((f) => [f.id, f]))
  const findings = attack.findings.map((f) => judged.get(f.id)
    ?? { ...f, status: f.status === 'confirmed' ? 'reproduced, awaiting review' : f.status })
  return {
    folder, model, findings, judged: Boolean(verdict), held: attack.held, checkerRuns: attack.checkerRuns,
    open: [...attack.open, ...(verdict?.notEstablished ?? ['no judge reviewed this component'])],
    objections: verdict?.objections ?? [],
  }
}

// A lane takes the next component when it has finished one.
const results = components.map(() => null)
let next = 0
await parallel(Array.from({ length: Math.min(lanes, components.length) }, () => async () => {
  while (next < components.length) {
    const i = next++
    try { results[i] = await hunt(components[i]) } catch (e) { log(`${components[i].folder}: ${e.message}`) }
  }
}))

const done = results.map((r, i) => r ?? { folder: components[i].folder, findings: [], judged: false, open: ['a stage failed; see the folder'] })
const count = (status) => done.flatMap((r) => r.findings).filter((f) => f.status === status).length
log(STATUS.map((status) => `${status}: ${count(status)}`).join(', '))
return { out, rules: scout.ruleCount, leftOut: scout.leftOut, components: done }
