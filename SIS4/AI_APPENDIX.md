# AI use appendix

I used ChatGPT to prepare the local performance test and report from the Week 12 handout.

## Original prompt

> this is a software testing class homworks sis number4
>
> can you make it and send me files to submit

## Generated work and measurements

ChatGPT wrote the [prediction](PREDICTION.md), [server](target.py), [workload](locustfile.py), [runner](run_level.py), [summary script](summarize.py) and [report](SIS4_Report.pdf). The [raw CSV files](results/) contain timings recorded by Locust during the four runs. I later asked ChatGPT to double-check the reported percentiles. It recalculated them from the individual request timings.

## Changes to the handout example

The generated server uses four worker slots and a 40 ms delay. This keeps the theoretical capacity at 100 requests per second. A fixed 100-item catalog defines the data volume. The workload keeps the 70:30 list-to-detail mix and uses a mean think time of 0.5 seconds. The four load levels span the predicted saturation point. Saving each completion makes the reported percentiles reproducible.
