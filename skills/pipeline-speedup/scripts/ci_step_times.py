#!/usr/bin/env python3
"""Per-job and per-step durations for GitHub Actions runs, via the gh CLI.

Read-only: it only calls `gh api` GET endpoints. Needs `gh` authenticated for
the repository.

  # median per step across the last N successful runs of a workflow
  python3 ci_step_times.py OWNER/REPO --workflow ci.yml [--runs 10] [--branch develop]

  # one run (optionally one attempt), e.g. to compare a cache-hit re-run
  python3 ci_step_times.py OWNER/REPO --run RUN_ID [--attempt 2]

Jobs in a workflow usually run in parallel, so the wall time is set by the
slowest job; that job's slowest steps are where time can actually be saved.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import statistics
import subprocess
from collections import defaultdict
from urllib.parse import quote


def gh(path: str):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def seconds(start, end):
    if not start or not end:
        return None
    parse = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))  # noqa: E731
    return (parse(end) - parse(start)).total_seconds()


def jobs_for(repo: str, run_id: int, attempt: int | None):
    path = f"repos/{repo}/actions/runs/{run_id}"
    path += f"/attempts/{attempt}/jobs" if attempt else "/jobs"
    return gh(path + "?per_page=100")["jobs"]


def show_run(repo: str, run_id: int, attempt: int | None, floor: float) -> None:
    for job in jobs_for(repo, run_id, attempt):
        total = seconds(job["started_at"], job["completed_at"]) or 0
        print(f"\n{total:6.0f}s  == {job['name']} ({job['conclusion']})")
        for step in job["steps"]:
            s = seconds(step.get("started_at"), step.get("completed_at"))
            skipped = step.get("conclusion") == "skipped"
            if skipped or (s is not None and s >= floor):
                print(f"{s or 0:6.0f}s     {step['name']}" + ("  [skipped]" if skipped else ""))


def show_medians(repo: str, workflow: str, runs: int, branch: str | None, floor: float) -> None:
    query = f"repos/{repo}/actions/workflows/{quote(workflow, safe='')}/runs?status=success&per_page={runs}"
    if branch:
        query += f"&branch={quote(branch, safe='')}"
    run_list = gh(query)["workflow_runs"][:runs]
    if not run_list:
        raise SystemExit("no successful runs found")
    walls, job_times, step_times = [], defaultdict(list), defaultdict(list)
    for run in run_list:
        walls.append(seconds(run["run_started_at"], run["updated_at"]))
        for job in jobs_for(repo, run["id"], None):
            job_times[job["name"]].append(seconds(job["started_at"], job["completed_at"]) or 0)
            for step in job["steps"]:
                s = seconds(step.get("started_at"), step.get("completed_at"))
                if s is not None:
                    step_times[(job["name"], step["name"])].append(s)
    walls = [w for w in walls if w is not None]
    print(f"{len(run_list)} successful runs; wall time median {statistics.median(walls)/60:.1f} min,"
          f" max {max(walls)/60:.1f} min")
    for job, times in sorted(job_times.items(), key=lambda kv: -statistics.median(kv[1])):
        print(f"\n{statistics.median(times):6.0f}s  == {job}  (range {min(times):.0f}-{max(times):.0f}s)")
        steps = [(statistics.median(v), name) for (j, name), v in step_times.items() if j == job]
        for med, name in sorted(steps, reverse=True):
            if med >= floor:
                print(f"{med:6.0f}s     {name}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("repo", help="OWNER/REPO")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--workflow", help="workflow file name, e.g. ci.yml")
    mode.add_argument("--run", type=int, help="one run id")
    ap.add_argument("--runs", type=int, default=10, help="successful runs to aggregate (default 10)")
    ap.add_argument("--branch", help="only runs on this branch")
    ap.add_argument("--attempt", type=int, help="attempt number for --run")
    ap.add_argument("--floor", type=float, default=2, help="hide steps shorter than this (s)")
    a = ap.parse_args()
    if a.run:
        show_run(a.repo, a.run, a.attempt, a.floor)
    else:
        show_medians(a.repo, a.workflow, a.runs, a.branch, a.floor)


if __name__ == "__main__":
    main()
