# Performance test plan
Use k6 or Locust with realistic payload distributions. Ramp 10 -> 50 -> 100 -> 250 virtual users; capture throughput, p50/p95/p99 latency, error rate, CPU, memory, DB pool saturation, Kafka lag and outbox age. Test steady state, burst, soak (2h) and recovery. Do not claim capacity without storing raw output, environment details and commit SHA.
