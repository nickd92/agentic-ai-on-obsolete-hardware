# Gemma 4 Reference Model

Configuration snapshot: December 2, 2026.

## Model

- Gemma 4 26B-A4B Instruct
- Quantization-aware trained variant
- Weight format: Q4_0
- Multimodal projector: Q8_0

## Runtime Configuration

| Parameter | Value |
|---|---|
| Context size | 57344 |
| Batch size | 1024 |
| Microbatch size | 1024 |
| CPU threads | 8 |
| Batch threads | 8 |
| GPU layers requested | 99 |
| CPU MoE layers | 18 |
| KV cache K | Q8_0 |
| KV cache V | Q8_0 |
| Prompt caching | Enabled |
| Cache reuse | 256 |
| Parallel slots | 1 |
| Reasoning | On |
| Reasoning budget | 4096 |
| Multimodal projector offloading | Disabled |

## Inference Engine

llama.cpp commit:
7cf1c54a96d4e950ffa614b94babf762803a8de7

## Agentic Framework

OpenClaw 2026.11.6 (06afb10).

## Status

Operational reference model.

Historical benchmark results will be documented
separately because earlier experiments used different
context sizes, expert placement and speculative
decoding configurations.
