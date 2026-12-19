# GapSound

Side channels in confidential (TEE-based) LLM inference, and how the defenses people already deploy interact.
CSE 588 project.

A confidential VM keeps the cloud host from reading a model server's memory, but the host can still watch *which*
memory pages are touched and *when*. Other users of the same server can time the shared prefix cache, and anyone on
the network can watch the encrypted response stream. Each of these threats has a deployed fix (per-org or per-user
cache isolation, turning prefix caching off, response padding). This project measures every attacker against every
combination of those fixes, to see where a fix for one attacker helps or hurts another.

## Attackers and questions
- **Host** (emulated hypervisor watching KV-cache page accesses): are two requests from the same user? from the same
  app? which earlier request is this message's previous turn?
- **Other user** (PromptPeek-style probe): is someone else's prompt in the cache? (time to first token)
- **Network** (Whisper Leak-style): which app is this? is the reply long or short? (sizes and timing of the stream)

Defenses: shared cache, per-org salt, per-user salt, no prefix caching; each with and without response padding.
Traffic: simulated chat sessions at 10/50/90% of server capacity, plus a memory-pressure pass. Metric: AUROC.

## Findings
From the paper's run (`results/main/summary.md`) at 50% of server capacity. AUROC, where 0.5 is chance.

**No cache setting stops all three attackers.**

**Per-user salts** stop another user's cache-timing probe (same-org 0.96 → 0.45) but make the host's same-user linking from page accesses stronger (0.80 → 0.90), while same-app linking falls to chance (0.62 → 0.50).

**Per-org salts** stop the cross-org probe (0.91 → 0.55) but not the same-org one (0.87).

**Turning prefix caching off** blocks the probe and weakens the page channel (same-user 0.60), but the host still links a user's requests from timing and size alone (0.79), the network attacker identifies the app better (0.60 → 0.71 unpadded), and p90 time to first token rises from 0.97 s to 4.11 s.

**Response padding** only modestly blunts app identification (0.60 → 0.52 on a shared cache); long versus short replies stay fully distinguishable (1.00).

Takeaway: deployed defenses should be evaluated against all three attackers together, because a fix aimed at one can open or widen another. Tables for 10%, 50% and 90% load are in `results/main/summary.md`, and the memory-pressure pass is in `results/main/pressure/summary.md`.

## Layout
- `v2/` — the current experiment (see `v2/README.md` for details and design decisions)
  - `workload.py`, `content.py` — scripted multi-turn chat sessions for four apps (tax, HR, clinic, legal)
  - `pregen.py` — the model writes every reply once; `replay.py` replays sessions as live, concurrent traffic
  - `calibrate.py` — server capacity; `slicer.py` — time-sliced page-access tracer (runs as root)
  - `analyze2.py` — all attackers × all defenses; `run_all.sh` — the whole pipeline
  - `sim_test.py`, `bench_tracer.py`, `perturb_compare.py`, `check_layout.py` — tests and tracer benchmarks
- `hostview.py` — page-tracking helpers (pagemap, idle-page bitmap) shared by both versions
- `run_exp.*`, `analyze.py`, `smoke.sh`, `trace_check.*` — the earlier, sequential version (checkpoint)
- `setup.sh` — VM setup (vLLM CPU build, Python env); `runner.py` — runs job scripts dropped into `jobs/`
- `results/main/` — **the paper's run**: `summary.md`, `pressure/summary.md`, `figures/` (made by `v2/make_figures.py`)
- `results/` — other runs (earlier versions and tests)

## Running
Inside an Ubuntu VM (tested: UTM on Apple silicon, 16 vCPUs, 16 GB RAM) with this folder at `/mnt/gapsound`:

    bash setup.sh                          # once
    sudo bash v2/run_all.sh                # full run, ~15 h; resumable with RUN=<results dir>

The model is Qwen2.5-0.5B-Instruct served by vLLM on CPU. Results land in `results/v2-<timestamp>/summary.md` (the paper's run is `results/main/`).

## Limitations
The host is emulated from inside the guest (Linux idle-page tracking, not real nested page tables); user messages
are scripted and replies are pre-generated then replayed; one small model on CPU; the tracer slightly perturbs
timing.
