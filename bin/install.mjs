#!/usr/bin/env node
import { cp, mkdir, access } from 'node:fs/promises'
import { constants } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, join, resolve } from 'node:path'
import { homedir } from 'node:os'
const args = process.argv.slice(2)
const usage = 'shilpikaar install --agent codex|claude --scope project|user'
if (!args.length || args.includes('--help')) { console.log(usage); process.exit(0) }
const option = k => args[args.indexOf(k)+1]
const agent = option('--agent'), scope = option('--scope')
if (args[0] !== 'install' || args.length !== 5 || !args.includes('--agent') || !args.includes('--scope') || !['codex','claude'].includes(agent) || !['project','user'].includes(scope)) {
  console.error(usage); process.exit(1)
}
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const folder = agent === 'codex' ? '.agents' : '.claude'
const target = join(scope === 'user' ? homedir() : process.cwd(), folder, 'skills', 'shilpikaar')
try {
  try { await access(target, constants.F_OK); throw new Error('Destination exists. Back it up or remove it before reinstalling: '+target) }
  catch (e) { if (e.code !== 'ENOENT') throw e }
  await mkdir(dirname(target), { recursive: true })
  await mkdir(target)
  for (const name of ['SKILL.md','scripts','agents']) await cp(join(root,name), join(target,name), {recursive:true, errorOnExist:true, force:false})
  console.log('Installed Shilpikaar to '+target)
} catch (e) { console.error(e.message); process.exitCode=1 }
