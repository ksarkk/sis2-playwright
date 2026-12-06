"""Run one fixed-load Locust experiment against the local catalog."""
from locust.env import Environment
from locustfile import CatalogUser
import argparse
import csv
import time
from pathlib import Path
import gevent

parser = argparse.ArgumentParser()
parser.add_argument("users", type=int, choices=[15, 35, 55, 85])
args = parser.parse_args()
env = Environment(user_classes=[CatalogUser])
runner = env.create_local_runner()
samples = []
start = end = 0.0


@env.events.request.add_listener
def record(name, response_time, exception, **kwargs):
    now = time.perf_counter()
    if start <= now < end:
        samples.append((round(now - start, 6), name, round(response_time, 4),
                        int(exception is not None)))


try:
    runner.start(args.users, spawn_rate=10)
    runner.spawning_greenlet.join()
    gevent.sleep(10)
    start = time.perf_counter()
    end = start + 60
    gevent.sleep(60)
finally:
    runner.quit()

directory = Path("results")
directory.mkdir(exist_ok=True)
with (directory / f"users_{args.users}.csv").open("w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["completed_s", "operation", "response_ms", "failed"])
    writer.writerows(samples)
print(f"{args.users} users: {len(samples)} requests in 60 s", flush=True)
