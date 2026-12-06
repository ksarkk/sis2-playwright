# AI use appendix

## Prompt and input

The student supplied the Week 12 performance testing handout and the following prompt verbatim:

> this is a software testing class homworks sis number4
>
> can you make it and send me files to submit

## Raw AI output

The assistant wrote the project files directly. The verbatim generated prediction is in PREDICTION.md. The generated target, workload, runner and analysis are in target.py, locustfile.py, run_level.py and summarize.py. The submitted report contains the assistant's written analysis. These files are the AI-produced work itself. The CSV request records were emitted by the running program. The student did not provide any measurements.

Progress message, verbatim:

> I’ve recorded the prediction before testing. I’ll run four load levels on a local catalog service and keep the request-level timings so the report’s percentiles can be checked.

## Changes to the supplied example and reasons

The assistant changed five workers to four and a 50 ms delay to 40 ms. This preserves the ideal 100 req/s capacity while changing the concurrency limit. It replaced the generic JSON echo with a fixed catalog so the operations and data volume are defined. It kept the handout's 7:3 weights, reduced average think time to 0.5 s, and selected levels on both sides of the calculated knee. A fixed-window Locust runner and nearest-rank summary script make it possible to audit every reported percentile from individual requests.

No student edits or independent verification by the student were recorded when the files were prepared.
