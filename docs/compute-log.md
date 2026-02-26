## Compute Log — PR 4

==================================================
SESTEM INFORMATION
==================================================
OS:         Windows 10
Version:    10.0.19045
Machine:    AMD64
Processor:  Intel64 Family 6 Model 78 Stepping 3, GenuineIntel
Python:     3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]

Benchmark 1 — sum(range(5,000,000))
  Result:  12,499,997,500,000
  Time:    0.1365 seconds

Benchmark 2 — list comprehension (n=1,000,000)
  First 5: [0, 1, 4, 9, 16]
  Time:    0.1145 seconds

Benchmark 3 — string join (n=100,000)
  Length:  588,889 characters
  Time:    0.0275 seconds

==================================================
SUMMARY
==================================================
  sum benchmark:    0.1365s
  list benchmark:   0.1145s
  string benchmark: 0.0275s

=================================================
##RAM
=================================================
  Total RAM: 12 GB
