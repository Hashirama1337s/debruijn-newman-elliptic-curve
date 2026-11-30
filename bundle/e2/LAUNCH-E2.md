# LAUNCH-E2 - evening launch plan for BAR-E2-MAIN (sealed 16ed9a10d6); not launched yet

Needs: the coordinator's relayed go, evening hours, and a ruling on worker count (doctrine #40 "at most two capped jobs at once"
vs the A45 precedent of 9 walkers; each walker is a memcap-2-GB job with measured peak 0.16-0.6 GB; the PC has 12 cores).

| workers | projected wall time (BAR-E0 projection 11.3 core-h; 50 pieces) |
|---|---|
| 2 (doctrine #40 literal) | about 6-7 h |
| 6 | about 2-2.5 h |
| 9 (A45 precedent) | about 1.5-2 h |

Commands (from <LAB>/e2):
1. `python <MEMCAP> 2 python <LABPY> go 16ed9a10d6 BAR-E2-MAIN.md ctl_e2_out.json`
2. `bash run_queue_e2.sh <NW>` in the background (resumable: rerun the same command after any interruption; finished pieces are
   skipped, killed pieces resume from their checkpoint).
3. Watcher: Monitor on `bash watch_e2.sh` (piece finished/failed lines, new error files, 20-minute stall, 30-minute heartbeat,
   exits on QUEUE DONE); re-arm on expiry.
4. After QUEUE DONE: `python cert_combine_e2.py run pieces_e2.txt 0 5000 374/1000 1/2 19/50 30 25 run/combine.json`, then
   `python negtests_e2.py run pieces_e2.txt 0 5000 374/1000 1/2 e2_b01 negtest_main.json`, then `python verdict_e2.py` (absolute
   paths; every Python under memcap), then settle with lab.py.
Kill rule: stop only the queue's own PIDs (and their child walkers, doctrine #129); never by image name.
