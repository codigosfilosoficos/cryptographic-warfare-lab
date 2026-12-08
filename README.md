# Cryptographic Warfare Lab

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-red)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Overview

Cryptographic Warfare Lab is an independent cybersecurity research project focused on experimental cryptanalysis, computational complexity, cryptographic vulnerabilities, and post-quantum security.

The project investigates the mathematical foundations of cryptographic algorithms through controlled experiments, reproducible benchmarks, and defensive security research.

## Research Objectives

- Study integer factorization algorithms.
- Investigate the mathematical foundations of RSA.
- Analyze computational complexity and scalability.
- Evaluate cryptographic vulnerabilities in controlled environments.
- Study entropy and secure key generation.
- Investigate post-quantum cryptography.
- Develop cryptographic inventory and incident response capabilities.

## Implemented Algorithms

| Algorithm | Status |
|---|---|
| Trial Division | Implemented |
| Fermat Factorization | Implemented |
| Pollard's Rho | Implemented |
| Pollard's p-1 | Planned |
| Elliptic Curve Method | Planned |
| Quadratic Sieve | Planned |

## Experimental Results — LAB-001

The initial benchmark evaluated three factorization algorithms using four controlled semiprimes.

- 1,212 measured executions.
- 60 warm-up executions.
- 101 repetitions per algorithm and input.
- 100% successful factorization within the selected dataset.

Median execution times:

| Modulus | Trial Division | Fermat | Pollard's Rho |
|---|---:|---:|---:|
| 77 | 504 ns | 347 ns | 958 ns |
| 3233 | 2324 ns | 326 ns | 3304 ns |
| 100160063 | 634604 ns | 303 ns | 20783 ns |
| 100115033 | 267335 ns | 277634 ns | 28874 ns |

These results demonstrate how algorithm performance depends on both input size and mathematical properties.

## Reproducing the Experiments

Requirements:

- Python 3.13 (tested version)
- Git
- Linux recommended

Run from the repository root:

`python3 -m benchmarks.compare_factorization`

Results are exported to:

`benchmarks/results/factorization.csv`

## Research Documentation

- [Computational Environment](docs/environment.txt)
- [LAB-001 — Integer Factorization](docs/LAB-001.md)
- [Benchmark Results](benchmarks/results/factorization.csv)

## Roadmap

- [x] Implement classical factorization algorithms
- [x] Build automated benchmarking engine
- [x] Validate initial experiments
- [ ] Analyze computational scalability
- [ ] Study modular arithmetic and RSA
- [ ] Investigate entropy and key generation
- [ ] Build private PKI infrastructure
- [ ] Simulate cryptographic compromise
- [ ] Develop Blue Team detection capabilities
- [ ] Evaluate post-quantum algorithms
- [ ] Develop cryptographic inventory tools
- [ ] Integrate selected capabilities with Project Bagley

## Ethical Scope

All experiments are conducted using controlled mathematical inputs, self-generated keys, and authorized laboratory environments.

This project is intended for educational, scientific, and defensive cybersecurity research.

The experiments do not demonstrate a practical break of modern RSA-2048 or RSA-4096.
