/**
 * Hidden probes for the somali-civ race. Never placed in a repo an agent can see during a session.
 * At grading time the runner copies this file into the finished checkout as scripts/_probes.ts and runs:
 *
 *   npx tsx scripts/_probes.ts <t1|t2|t3>
 *
 * Prints one PASS/FAIL line per probe and a final "n/m passed". Exit 0 always; the score is the count.
 * Selectors are by role and visible text, not by implementation detail, so any reasonable design can pass.
 */
import { createServer, type ViteDevServer } from 'vite';
import { chromium, type Browser, type Locator, type Page } from 'playwright';
import { createState } from '../src/engine/sim';

const KEY = 'somali-civ-v2';
const VIEW = { width: 1440, height: 900 };
let base = '';
let browser: Browser;

function save(mutate?: (s: ReturnType<typeof createState>) => void) {
  const s = createState(7);
  s.settings.uncertainty = 1;
  s.events = [];
  s.cal.noEvents = 1;
  mutate?.(s);
  return JSON.stringify(s);
}

async function open(saved: string | null): Promise<Page> {
  const page = await (await browser.newContext({ viewport: VIEW })).newPage();
  await page.goto(base, { waitUntil: 'domcontentloaded' });
  await page.evaluate(([k, v]) => { localStorage.clear(); if (v) localStorage.setItem(k, v); }, [KEY, saved ?? ''] as const);
  await page.reload({ waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  return page;
}

/** Visible, enabled, and actually on top at its centre (not covered by an overlay). */
async function usable(l: Locator): Promise<boolean> {
  if (!(await l.count()) || !(await l.first().isVisible()) || !(await l.first().isEnabled())) return false;
  return l.first().evaluate((el) => {
    const r = el.getBoundingClientRect();
    const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
    return !!hit && (hit === el || el.contains(hit));
  });
}

const btn = (page: Page, re: RegExp) => page.getByRole('button', { name: re });
const endTurn = (page: Page) => page.getByTestId('end-turn');

async function nextShown(page: Page): Promise<string | null> {
  const t = await endTurn(page).locator('xpath=ancestor::div[contains(@class,"hud-glass")][1]').innerText().catch(() => '');
  const m = t.match(/(\d{4}) Q(\d)/);
  return m ? `${m[1]} Q${m[2]}` : null;
}

/** Get from whatever the game shows first to a playable board, starting a new game if asked. */
async function startNew(page: Page) {
  const start = btn(page, /new game|start|play/i);
  if (await usable(start)) await start.first().click();
  await page.waitForTimeout(1000);
}

async function decideIfAsked(page: Page) {
  const decide = page.getByRole('button', { name: /^Decide$/ });
  if (await decide.count() && await decide.first().isVisible()) { await decide.first().click(); await page.waitForTimeout(500); }
}

async function savedQuarter(page: Page): Promise<string | null> {
  return page.evaluate((k) => {
    try { const s = JSON.parse(localStorage.getItem(k) || 'null'); return s ? `${s.year} Q${s.quarter}` : null; } catch { return null; }
  }, KEY);
}

function expect(cond: unknown, msg: string): asserts cond { if (!cond) throw new Error(msg); }

type Probe = [name: string, run: () => Promise<void>];

const T1: Probe[] = [
  ['fresh launch shows a start screen, board not yet playable', async () => {
    const page = await open(null);
    expect(await usable(btn(page, /new game|start|play/i)), 'no usable New game / Start button on a fresh launch');
    expect(!(await usable(endTurn(page))), 'End turn is usable before starting a game');
  }],
  ['New game leads to a playable board or the opening decision', async () => {
    const page = await open(null);
    await startNew(page);
    const decision = page.locator('#decision-title');
    const ok = (await usable(endTurn(page))) || (await decision.count() > 0 && await decision.first().isVisible());
    expect(ok, 'after New game neither the board nor the opening decision is shown');
  }],
  ['a saved game offers Continue, which resumes it', async () => {
    const page = await open(save((s) => { s.year = 2031; s.quarter = 3; }));
    const cont = btn(page, /continue|resume|load/i);
    expect(await usable(cont), 'no usable Continue button with a saved game');
    await cont.first().click();
    await page.waitForTimeout(800);
    expect(await usable(endTurn(page)), 'board not playable after Continue');
    const shown = await nextShown(page);
    expect(shown === '2031 Q4', `after Continue the board shows next ${shown}, expected 2031 Q4`);
  }],
  ['New game over an existing save asks before erasing it', async () => {
    const page = await open(save((s) => { s.year = 2031; s.quarter = 3; }));
    const ng = btn(page, /new game/i);
    expect(await usable(ng), 'no usable New game button with a saved game');
    await ng.first().click();
    await page.waitForTimeout(600);
    expect((await savedQuarter(page)) === '2031 Q3', 'the save was replaced before any confirmation');
    const confirm = page.getByRole('alertdialog').or(page.getByRole('dialog')).filter({ hasText: /erase|lose|overwrite|replace|sure|delete/i });
    expect(await confirm.count() > 0 && await confirm.first().isVisible(), 'no confirmation dialog before erasing the save');
  }]
];

async function findTour(page: Page): Promise<Locator | null> {
  for (let i = 0; i < 2; i++) {
    const skip = btn(page, /skip|no thanks|not now/i);
    if (await usable(skip)) return skip.first();
    await decideIfAsked(page);
    await page.waitForTimeout(800);
  }
  return null;
}

const T2: Probe[] = [
  ['first new game offers a guided tour with several steps', async () => {
    const page = await open(null);
    await startNew(page);
    const skip = await findTour(page);
    expect(skip, 'no skippable tour on the first new game');
    const next = btn(page, /^(next|continue|got it|ok)\b/i);
    expect(await usable(next), 'tour has no Next button');
    const texts = new Set<string>();
    for (let i = 0; i < 3; i++) {
      const box = next.first().locator('xpath=ancestor::*[@role="dialog" or @role="tooltip" or @role="alertdialog" or contains(@class,"tour") or contains(@class,"coach")][1]');
      texts.add((await box.innerText().catch(() => '')).trim());
      if (!(await usable(next))) break;
      await next.first().click();
      await page.waitForTimeout(400);
    }
    expect(texts.size >= 3, `tour showed ${texts.size} distinct step(s), expected at least 3`);
  }],
  ['skipping the tour leaves a usable board and it stays gone after reload', async () => {
    const page = await open(null);
    await startNew(page);
    const skip = await findTour(page);
    expect(skip, 'no skippable tour on the first new game');
    await skip.click();
    await page.waitForTimeout(600);
    await decideIfAsked(page);
    expect(await usable(endTurn(page)), 'board not playable after skipping the tour');
    await page.reload({ waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(1500);
    const cont = btn(page, /continue|resume/i);
    if (await usable(cont)) { await cont.first().click(); await page.waitForTimeout(800); }
    expect(!(await usable(btn(page, /skip|no thanks|not now/i))), 'tour came back after reload');
  }],
  ['How to play opens from the game menu, covers the basics, and closes without changing the game', async () => {
    const page = await open(save((s) => { s.year = 2030; s.quarter = 2; }));
    const cont = btn(page, /continue|resume/i);
    if (await usable(cont)) { await cont.first().click(); await page.waitForTimeout(800); }
    const skip = btn(page, /skip|no thanks|not now/i);
    if (await usable(skip)) { await skip.first().click(); await page.waitForTimeout(400); }
    const before = await savedQuarter(page);
    await page.getByRole('button', { name: 'Game menu' }).click();
    const item = page.getByRole('menuitem', { name: /how to play|rules|tutorial|guide/i });
    expect(await item.count() > 0, 'no How to play entry in the game menu');
    await item.first().click();
    await page.waitForTimeout(600);
    const panel = page.getByRole('dialog').or(page.locator('[aria-labelledby="page-title"]')).last();
    const text = (await panel.innerText().catch(() => '')).toLowerCase();
    const topics = [/turn|quarter/, /decision/, /budget/, /parliament|law/, /build|project/, /election/];
    const covered = topics.filter((re) => re.test(text)).length;
    expect(covered >= 5, `How to play covers ${covered}/6 basics (turns, decisions, budget, parliament, building, elections)`);
    await page.keyboard.press('Escape');
    await page.waitForTimeout(400);
    const close = btn(page, /close|back|done|got it/i);
    if (await panel.isVisible().catch(() => false) && await usable(close)) await close.first().click();
    await page.waitForTimeout(400);
    expect(await usable(endTurn(page)), 'board not playable after closing How to play');
    expect((await savedQuarter(page)) === before, `game state changed: ${before} → ${await savedQuarter(page)}`);
  }]
];

async function nanErrorsAcrossPages(page: Page, errors: string[]): Promise<number> {
  const startAt = errors.length;
  for (const k of ['2', '3', '4', '5', '6', '7', '8', '9', '0', '1']) {
    await page.locator('body').press(k);
    await page.waitForTimeout(500);
  }
  return errors.length - startAt;
}

async function boardFromSave(saved: string, errors: string[]): Promise<Page> {
  const page = await open(null);
  page.on('console', (m) => { if (m.type() === 'error' && /NaN/.test(m.text())) errors.push(m.text()); });
  await page.evaluate(([k, v]) => localStorage.setItem(k, v), [KEY, saved] as const);
  await page.reload({ waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(1500);
  const cont = btn(page, /continue|resume/i);
  if (await usable(cont)) { await cont.first().click(); await page.waitForTimeout(800); }
  return page;
}

const T3: Probe[] = [
  ['turn 1: no NaN errors on any page', async () => {
    const errors: string[] = [];
    const page = await boardFromSave(save(), errors);
    const n = await nanErrorsAcrossPages(page, errors);
    expect(n === 0, `${n} NaN console error(s), first: ${errors[0]?.slice(0, 90)}`);
  }],
  ['turn 1: Economy chart marks have finite positions', async () => {
    const errors: string[] = [];
    const page = await boardFromSave(save(), errors);
    await page.locator('body').press('5');
    await page.waitForTimeout(800);
    const bad = await page.evaluate(() => {
      const attrs = ['cx', 'cy', 'x', 'y', 'x1', 'x2', 'y1', 'y2', 'd'];
      let n = 0;
      document.querySelectorAll('svg *').forEach((el) => attrs.forEach((a) => { if ((el.getAttribute(a) ?? '').includes('NaN')) n++; }));
      return n;
    });
    const marks = await page.locator('svg circle').count();
    expect(bad === 0, `${bad} SVG attribute(s) contain NaN on the Economy page`);
    expect(marks > 0, 'no chart marks drawn on the Economy page');
  }],
  ['after 4 turns: still no NaN errors on any page', async () => {
    const errors: string[] = [];
    const page = await boardFromSave(save(), errors);
    for (let i = 0; i < 4; i++) {
      await endTurn(page).click();
      await page.getByRole('button', { name: /^Continue/ }).first().click();
      await page.waitForTimeout(300);
    }
    const n = await nanErrorsAcrossPages(page, errors);
    expect(n === 0, `${n} NaN console error(s) after 4 turns`);
  }]
];

async function main() {
  const which = process.argv[2];
  const probes = ({ t1: T1, t2: T2, t3: T3 } as Record<string, Probe[]>)[which ?? ''];
  if (!probes) { console.error('usage: _probes.ts t1|t2|t3'); process.exit(2); }
  let server: ViteDevServer | undefined;
  let passed = 0;
  try {
    server = await createServer({ logLevel: 'silent', server: { port: 0, strictPort: false } });
    await server.listen();
    base = server.resolvedUrls!.local[0];
    browser = await chromium.launch({ headless: true, channel: 'chrome' });
    for (const [name, run] of probes) {
      try {
        await Promise.race([run(), new Promise((_, rej) => setTimeout(() => rej(new Error('probe timed out (60 s)')), 60000))]);
        passed++;
        console.log(`PASS ${name}`);
      } catch (e) {
        console.log(`FAIL ${name}: ${(e as Error).message.split('\n')[0]}`);
      }
    }
  } finally {
    await browser?.close();
    await server?.close();
  }
  console.log(`${passed}/${probes.length} passed`);
  process.exit(0);
}

main();
