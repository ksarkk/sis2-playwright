# SIS 4 · Performance testing a local catalog

Read **SIS4_Report.pdf** for the requirement, results and conclusion. **PREDICTION.md** contains the estimates written before the experiment. **AI_APPENDIX.md** records AI assistance.

## Reproduce the experiment

Use Python 3.12 with pip. From this directory, install the test dependency in a virtual environment. On Windows, use the same selected Python interpreter in both terminals.

```sh
python -m venv .venv
```

Activate it with `source .venv/bin/activate` on Linux/macOS or `.venv\Scripts\Activate.ps1` in PowerShell. Then run:

```sh
python -m pip install -r requirements.txt
python target.py
```

Leave this terminal open. The server is ready when http://127.0.0.1:8000/items returns ten catalog entries. From a second terminal in the same directory, activate the environment and run these commands in order. Reruns replace the CSVs in results/. Use a fresh copy to preserve the submitted measurements.

```sh
python run_level.py 15
python run_level.py 35
python run_level.py 55
python run_level.py 85
python summarize.py
```

Once all levels finish, stop the server with Ctrl+C. The load generator exits after each level. Allow about five minutes for the full series.

## Test conditions

- Both processes ran on one Debian GNU/Linux 13 x86-64 execution host, kernel 6.18.64. The environment reported an AMD EPYC 9V45, 9 available logical CPUs and approximately 9.7 GiB visible memory. These are virtual environment readings. No CPU affinity or isolation was requested.
- Python 3.12.16, Locust 2.48.0, HTTP/1.1 over IPv4 loopback. One HTTP server process stayed up throughout. A separate Locust process ran each level.
- 100 fixed in-memory records with integer IDs 0–99. Lists return the first ten records. Detail requests choose one valid ID uniformly. Four shared service slots, each held for a 40 ms delay and the response write.
- The 70:30 operation weights are an assumption for a browse-heavy catalog. Each virtual user waits a uniformly random 0.4–0.6 seconds after a request before choosing its next task. The random sequence varies from run to run.
- Start users at 10 per second. Once the full user count is reached, warm up for 10 seconds and then count completions for exactly 60 seconds. Exclude ramp, warm-up and teardown. A request started before the window counts if it finishes inside it.
- One run per level. Count Locust request exceptions (including unsuccessful HTTP responses) as errors. No response-body assertions are applied.

## Verify the numbers

Each users_N.csv contains one row per measured completion, with its elapsed completion timestamp, normalized operation, response time in milliseconds and failure flag. summary.csv has separate aggregate and per-operation rows. The aggregate uses the combined request samples directly.

To check a percentile by hand in a spreadsheet, sort the applicable response times from smallest to largest and take the value at rank ceil(percentile × number of requests), counting from 1. Divide the request count by 60 for completed req/s. Divide failed requests by all requests in that same selection for the error rate.
