# Prediction recorded before testing

Four worker slots each hold a request for at least 40 ms. Ideal capacity is 4 / 0.040 = 100 req/s. Both catalog operations have the same service delay. With a uniform 0.4–0.6 s think time, one user below saturation should generate about 1 / (0.5 + 0.04) = 1.85 req/s. The predicted knee is 100 × 0.54 = 54 users.

At 15, 35, 55 and 85 users, unconstrained demand is roughly 28, 65, 102 and 157 req/s. Expected achieved rates are about 28, 65, 100 and 100 req/s. At 85 users the closed-loop model predicts mean response time around 85 / 100 − 0.5 = 0.35 s. This last estimate is a mean, not a percentile.

At 35 concurrent users, for GET /items with the detail operation running in the background, the acceptance thresholds are p95 < 100 ms, p99 < 150 ms and request error rate < 1% over a sustained 60-second fixed-load observation. Test on a single Linux host over loopback with 100 in-memory catalog entries. Assess thresholds over the full measurement interval.
