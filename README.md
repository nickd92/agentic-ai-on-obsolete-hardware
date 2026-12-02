# Project Maxwell


## Research Articles

- [Running Modern Agentic AI on Obsolete Hardware: Lessons from Project Maxwell](articles/001-running-agentic-ai-on-obsolete-hardware.md) — December 2, 2026

  An introduction to Project Maxwell, covering inference performance, agentic capabilities, tool-calling reliability, GPU memory optimization, and software-enforced security.

## Agentic AI on Obsolete Hardware

### Motivation

Modern artificial intelligence is often associated
with expensive accelerators, substantial memory
requirements and frequent hardware upgrades.

Project Maxwell investigates how far modern agentic
AI can be pushed using legacy commodity computing
hardware.

The objective is not simply to demonstrate that a
large language model can run on old hardware, but
to determine whether such systems can perform
useful, reliable and increasingly autonomous work.

### Experimental Platform

| Component | Specification |
|---|---|
| CPU | AMD FX-8300 |
| CPU generation | 2012 |
| GPU | NVIDIA Quadro M4000 |
| GPU generation | 2015 |
| GPU memory | 8 GiB |
| System memory | 24 GiB DDR3 |
| Motherboard | BIOSTAR TA970 |
| PCIe | Gen 2 x16 |
| Storage | Mechanical SATA HDD |
| Operating system | Ubuntu 24.04 LTS |
| Inference engine | llama.cpp |
| Agentic framework | OpenClaw |

### Research Areas

- Legacy CPU and GPU compatibility
- Hybrid CPU/GPU inference
- Mixture-of-experts model optimization
- Model quantization
- Speculative decoding
- Prompt caching and context management
- Agentic tool calling and reliability
- Human-in-the-loop safeguards
- Energy efficiency
- Local versus hosted inference economics

### Initial Accomplishments

The experimental platform currently supports:

- Gemma 4 26B-A4B QAT inference using Q4_0 weights
- Hybrid CPU/GPU expert placement
- Long-context inference
- Local agentic workflows using OpenClaw
- External tool integration through MCP
- Human approval of consequential actions
- Custom verification and data analysis tools

Historical performance measurements are being
organized and will be reproduced under controlled
benchmark conditions.

### Research Philosophy

The primary metric of success is useful work
accomplished with limited computational resources,
rather than raw inference throughput alone.

The project emphasizes reproducibility, transparency,
measurable results and practical utility.

Successful and unsuccessful experiments will
both be documented.

### Repository Organization

- [Hardware](hardware/)
- [Model configurations](models/)
- [Build configurations](configurations/)
- [Benchmarks](benchmarks/)
- [Agentic tests](agentic-tests/)
- [Research scripts](scripts/)
- [Experiment logs](experiments/)
- [Articles](articles/)

### Project Status

Active independent research project.

Gemma 4 serves as the initial reference model.
Additional open-weight models will be evaluated
as their inference implementations become available.

This project is conducted using personal computing
resources and is independent of institutional
research activities.

### License

Original project code is released under the MIT
License. Third-party software and models retain
their respective licenses.
