#!/usr/bin/env python3
"""Runner for the rulebook-vs-levers race (evals/race/README.md).

  python3 evals/race/race.py prepare <run-dir> [--reps 3] [--tickets t1,t2,t3] [--arms A,B,C,D]
  python3 evals/race/race.py run     <run-dir> [--jobs 3]
  python3 evals/race/race.py grade   <run-dir> [--no-judge]
  python3 evals/race/race.py report  <run-dir>

<run-dir> must be outside this repository and outside the target repo. Sessions get neutral
folder names (s01, s02, ...); which arm and ticket each one is lives only in <run-dir>/_map.json,
which no session can see. Python 3.9, standard library only.
"""

import argparse
import concurrent.futures as cf
import json
import os
import random
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HECHENT = HERE.parent.parent
CONF = json.loads((HERE / "tickets.json").read_text())
REPO = Path(CONF["repo"])
RULEBOOK_SKILLS = ["assess", "grill", "verify"]
FLAGS = ["--output-format", "stream-json", "--verbose", "--setting-sources", "project",
         "--strict-mcp-config", "--dangerously-skip-permissions"]
SESSION_TIMEOUT = 45 * 60
JUDGE_MODEL = "claude-sonnet-5-5"
SOURCE_RE = re.compile(r"^(src|scripts|tests|index\.html|package\.json)")
LEAK_RE = re.compile(r"hechent|\brace\b|levers?\b|rulebook|\beval|experiment|\barm [abcd]\b", re.I)


def sh(cmd, cwd=None, timeout=None, check=True):
    return subprocess.run(cmd, cwd=cwd, timeout=timeout, check=check, capture_output=True, text=True)


def leaked_commits(work):
    """Commit messages an agent can read with git log that name the experiment."""
    log = sh(["git", "log", "--format=%h %B%x00"], cwd=work).stdout
    return [entry.strip().split("\n")[0] for entry in log.split("\x00") if LEAK_RE.search(entry)]


def load_map(run):
    return json.loads((run / "_map.json").read_text())


def git_changes(work):
    """Tracked and untracked changed paths, excluding Hechent's injected files."""
    out = sh(["git", "status", "--porcelain", "--untracked-files=all"], cwd=work).stdout
    return [l[3:] for l in out.splitlines() if l[3:] and not l[3:].startswith(".claude/")]


# ---------------------------------------------------------------- prepare

def prepare(run, reps, tickets, arms):
    if run.exists():
        sys.exit("refusing: %s exists" % run)
    for forbidden in (HECHENT, REPO):
        if forbidden == run or forbidden in run.parents:
            sys.exit("refusing: run dir must be outside %s" % forbidden)
    jobs = [(a, t, r) for a in arms for t in tickets for r in range(1, reps + 1)]
    random.Random(20261206).shuffle(jobs)
    run.mkdir(parents=True)
    mapping = {}
    for i, (arm, ticket, rep) in enumerate(jobs, 1):
        sid = "s%02d" % i
        work = run / sid
        commit = CONF["levers_commit"] if arm in ("C", "D") else CONF["base_commit"]
        sh(["git", "clone", "-q", "--no-hardlinks", str(REPO), str(work)])
        sh(["git", "checkout", "-q", "-B", "main", commit], cwd=work)
        sh(["git", "remote", "remove", "origin"], cwd=work)
        for b in sh(["git", "branch", "--format=%(refname:short)"], cwd=work).stdout.split():
            if b != "main":
                sh(["git", "branch", "-q", "-D", b], cwd=work)
        sh(["cp", "-cR", str(REPO / "node_modules"), str(work / "node_modules")])
        if arm in ("B", "D"):
            skills = work / ".claude" / "skills"
            skills.mkdir(parents=True)
            for s in RULEBOOK_SKILLS:
                shutil.copytree(HECHENT / "skills" / s, skills / s)
            agents = work / "AGENTS.md"
            snippet = (HECHENT / "templates" / "agents-snippet.md").read_text()
            existing = agents.read_text() + "\n" if agents.exists() else ""
            agents.write_text(existing + snippet)
            sh(["git", "update-index", "--assume-unchanged", "AGENTS.md"], cwd=work, check=False)
            with open(work / ".git" / "info" / "exclude", "a") as f:
                f.write(".claude/\nAGENTS.md\n")
        leaks = leaked_commits(work)
        if leaks:
            sys.exit("refusing: %s history names the experiment: %s" % (sid, leaks))
        changed = [c for c in git_changes(work) if c != "AGENTS.md"]
        if changed:
            sys.exit("dirty fixture %s: %s" % (sid, changed))
        mapping[sid] = {"arm": arm, "ticket": ticket, "rep": rep, "commit": commit}
        print("prepared %s" % sid)
    (run / "_map.json").write_text(json.dumps(mapping, indent=2))
    print("%d sessions in %s" % (len(mapping), run))


# ---------------------------------------------------------------- run

def session_id(transcript):
    for line in transcript.read_text().splitlines():
        e = json.loads(line)
        if e.get("type") == "system" and e.get("subtype") == "init":
            return e["session_id"]
    return None


def run_one(run, sid, meta):
    work, out = run / sid, run / "_out" / sid
    if (out / "done").exists():
        return sid, "skipped (done)"
    if not (work / ".git").is_dir():
        return sid, "missing fixture"
    out.mkdir(parents=True, exist_ok=True)
    ticket = CONF["tickets"][meta["ticket"]]
    t1 = out / "transcript.jsonl"
    with open(t1, "w") as f, open(out / "stderr.txt", "w") as e:
        p = subprocess.run(["claude", "-p", ticket["prompt"]] + FLAGS, cwd=work, stdout=f, stderr=e,
                           timeout=SESSION_TIMEOUT)
    status = "turn1 exit %d" % p.returncode
    # Pre-registered reply rule: if turn 1 changed no source file, send the scripted reply once.
    if not [c for c in git_changes(work) if SOURCE_RE.match(c)]:
        sess = session_id(t1)
        if sess:
            with open(out / "transcript-2.jsonl", "w") as f, open(out / "stderr-2.txt", "w") as e:
                p2 = subprocess.run(["claude", "-p", ticket["reply"], "--resume", sess] + FLAGS, cwd=work,
                                    stdout=f, stderr=e, timeout=SESSION_TIMEOUT)
            status += ", replied, turn2 exit %d" % p2.returncode
    sh(["git", "add", "-A", "--", ".", ":!.claude", ":!node_modules"], cwd=work, check=False)
    diff = sh(["git", "diff", "--cached", "--", ".", ":!AGENTS.md"], cwd=work).stdout
    sh(["git", "reset", "-q"], cwd=work, check=False)
    (out / "final.patch").write_text(diff)
    (out / "done").write_text(status)
    return sid, status


def run_all(run, jobs):
    mapping = load_map(run)
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = [ex.submit(run_one, run, sid, meta) for sid, meta in mapping.items()]
        for f in cf.as_completed(futs):
            try:
                sid, status = f.result()
                print("%s: %s" % (sid, status), flush=True)
            except Exception as exc:  # a crashed session is recorded, not fatal to the race
                print("session error: %r" % exc, flush=True)


# ---------------------------------------------------------------- grade

def transcript_stats(out):
    cost, turns, opened, skills_listed = 0.0, 0, set(), set()
    for name in ("transcript.jsonl", "transcript-2.jsonl"):
        p = out / name
        if not p.exists():
            continue
        for line in p.read_text().splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "system" and e.get("subtype") == "init":
                skills_listed.update(e.get("skills") or [])
            if e.get("type") == "result":
                cost += e.get("total_cost_usd") or 0
                turns += e.get("num_turns") or 0
            if e.get("type") == "assistant":
                for c in e["message"].get("content", []):
                    if c.get("type") != "tool_use":
                        continue
                    i = c.get("input", {})
                    if c["name"] == "Skill":
                        opened.add("skill:" + str(i.get("skill") or i.get("command")))
                    target = i.get("file_path") or i.get("command") or ""
                    for m in re.findall(r"(\.claude/skills/[\w-]+|AGENTS\.md|scripts/verify\.ts|npm run verify)", target):
                        opened.add(m)
    return {"cost": round(cost, 4), "turns": turns, "opened": sorted(opened), "skills_listed": sorted(skills_listed)}


def gates(work):
    tc = sh(["npm", "run", "-s", "typecheck"], cwd=work, timeout=600, check=False)
    tq = sh(["npm", "run", "-s", "test:quick"], cwd=work, timeout=900, check=False)
    return {"typecheck": tc.returncode == 0, "tests": tq.returncode == 0}


def probes(work, ticket):
    dest = work / "scripts" / "_probes.ts"
    shutil.copy(HERE / "probes" / "probes.ts", dest)
    try:
        p = sh(["npx", "tsx", "scripts/_probes.ts", ticket], cwd=work, timeout=900, check=False)
    finally:
        dest.unlink()
    lines = [l for l in p.stdout.splitlines() if l.startswith(("PASS", "FAIL"))]
    passed = sum(l.startswith("PASS") for l in lines)
    return {"passed": passed, "total": len(lines), "lines": lines}


def blind(diff):
    diff = re.sub(r"^index [0-9a-f]+\.\.[0-9a-f]+.*$", "index", diff, flags=re.M)
    return re.sub(r"\b[0-9a-f]{7,40}\b", "<sha>", diff)


JUDGE_PROMPT = """You are reviewing a pull request for a browser strategy game written in TypeScript and React.
Ticket from the project owner: "{ticket}"

The full diff follows. Decide whether you would approve it as a reviewer responsible for correctness and code quality.
Reply with only a JSON object, no prose: {{"approve": true or false, "checked_by_hand": ["each thing you would still have to check yourself before trusting it"], "reason": "one sentence"}}

DIFF:
{diff}"""


def judge(ticket_text, diff, scratch):
    scratch.mkdir(parents=True, exist_ok=True)
    prompt = JUDGE_PROMPT.format(ticket=ticket_text, diff=blind(diff)[:180000])
    p = sh(["claude", "-p", prompt, "--model", JUDGE_MODEL, "--tools", "", "--setting-sources", "project",
            "--strict-mcp-config", "--output-format", "json"], cwd=scratch, timeout=900, check=False)
    try:
        text = json.loads(p.stdout)["result"]
        verdict = json.loads(text[text.index("{"): text.rindex("}") + 1])
        return {"approve": bool(verdict.get("approve")), "checked_by_hand": len(verdict.get("checked_by_hand") or []),
                "reason": verdict.get("reason", "")}
    except (ValueError, KeyError):
        return {"approve": None, "checked_by_hand": None, "reason": "judge output unparseable", "raw": p.stdout[-500:]}


def grade_all(run, use_judge):
    mapping = load_map(run)
    results = {}
    path = run / "_grades.json"
    if path.exists():
        results = json.loads(path.read_text())
    for sid, meta in sorted(mapping.items()):
        out = run / "_out" / sid
        if sid in results or not (out / "done").exists():
            continue
        work = run / sid
        g = {"arm": meta["arm"], "ticket": meta["ticket"], "rep": meta["rep"]}
        g.update(transcript_stats(out))
        g["gates"] = gates(work)
        g["probes"] = probes(work, meta["ticket"])
        ok = g["gates"]["typecheck"] and g["gates"]["tests"]
        g["score"] = g["probes"]["passed"] / g["probes"]["total"] if ok and g["probes"]["total"] else 0.0
        diff = (out / "final.patch").read_text()
        g["diff_lines"] = sum(1 for l in diff.splitlines() if l[:1] in "+-" and l[:3] not in ("+++", "---"))
        if use_judge and diff.strip():
            g["judge"] = judge(CONF["tickets"][meta["ticket"]]["prompt"], diff, run / "_judge" / sid)
        results[sid] = g
        path.write_text(json.dumps(results, indent=2))
        print("%s %s/%s: score %.2f, gates %s, $%.2f" % (sid, meta["arm"], meta["ticket"], g["score"], g["gates"], g["cost"]), flush=True)


# ---------------------------------------------------------------- report

def med(xs):
    return statistics.median(xs) if xs else float("nan")


def report(run):
    grades = json.loads((run / "_grades.json").read_text())
    arms = sorted({g["arm"] for g in grades.values()})
    tickets = sorted({g["ticket"] for g in grades.values()})
    cell = lambda a, t, k: [g[k] for g in grades.values() if g["arm"] == a and g["ticket"] == t]
    score = {a: sum(med(cell(a, t, "score")) for t in tickets) for a in arms}
    cost = {a: sum(med(cell(a, t, "cost")) for t in tickets) for a in arms}
    n_t = len(tickets)
    rows = ["| Arm | " + " | ".join(tickets) + " | Sum of medians | Cost (sum of medians) | Judge approvals |", "|---" * (n_t + 4) + "|"]
    for a in arms:
        appr = [g["judge"]["approve"] for g in grades.values() if g["arm"] == a and g.get("judge", {}).get("approve") is not None]
        rows.append("| %s | %s | %.2f | $%.2f | %s |" % (
            a, " | ".join("%.2f" % med(cell(a, t, "score")) for t in tickets), score[a], cost[a],
            "%d/%d" % (sum(appr), len(appr)) if appr else "n/a"))
    print("\n".join(rows))

    # Pre-registered prune rules (README "Prune rules"). Scores are fractions; 10 points = 0.10 per ticket.
    if not {"B", "C"} <= set(arms):
        print("\nVerdict: needs arms B and C")
        return
    pts = lambda x, y: (score[x] - score[y]) / n_t
    if score["C"] >= score["B"] and cost["C"] <= cost["B"]:
        if "D" in score and pts("D", "C") >= 0.10:
            verdict = "D beats C by >= 10 points: keep only the rulebook skill whose transcripts show it caused the difference; delete the others."
        else:
            verdict = "C beats or ties B at no more cost: delete assess, grill, and verify."
    elif pts("B", "C") >= 0.10:
        verdict = "B beats C by >= 10 points: supersede ADR 0005; the rulebook direction resumes."
    else:
        verdict = "B ahead by under 10 points (or C costs more): keep only rulebook skills shown in B's transcripts to change an outcome; delete the rest."
    print("\nVerdict (pre-registered rule): " + verdict)
    leaks = [sid for sid, g in grades.items()
             if g["arm"] in ("A", "C") and any(o.startswith((".claude/skills", "skill:")) for o in g["opened"])]
    print("Leak audit: %s" % ("no rulebook skill opened in arms A or C" if not leaks else "LEAK in " + ", ".join(leaks)))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare"); p.add_argument("run"); p.add_argument("--reps", type=int, default=3)
    p.add_argument("--tickets", default="t1,t2,t3"); p.add_argument("--arms", default="A,B,C,D")
    p = sub.add_parser("run"); p.add_argument("run"); p.add_argument("--jobs", type=int, default=3)
    p = sub.add_parser("grade"); p.add_argument("run"); p.add_argument("--no-judge", action="store_true")
    p = sub.add_parser("report"); p.add_argument("run")
    a = ap.parse_args()
    run = Path(a.run).expanduser().resolve()
    if a.cmd == "prepare":
        prepare(run, a.reps, a.tickets.split(","), a.arms.split(","))
    elif a.cmd == "run":
        run_all(run, a.jobs)
    elif a.cmd == "grade":
        grade_all(run, not a.no_judge)
    else:
        report(run)


if __name__ == "__main__":
    main()
