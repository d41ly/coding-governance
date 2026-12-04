export const meta = { name: 'runtime-spike', description: 'one role-typed agent with a schema' }
// The runtime spike's act (TOOL-dWellOiledMachine-1): the work order's role, text and schema arrive in
// `args`, and the script returns exactly what agent() resolved to.
async function runSpikeAgent(cfg) {
  return await agent(cfg.text, { label: 'spike', agentType: cfg.role, schema: cfg.schema })
}
return await runSpikeAgent(typeof args === 'string' ? JSON.parse(args) : args)
