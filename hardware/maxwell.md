# Maxwell Experimental Platform

Hardware and software snapshot: December 2, 2026.

## Processor

- AMD FX-8300 (Piledriver)
- Four modules, eight integer cores
- CPU frequency range: 1.4-3.3 GHz
- L2 cache: 8 MiB
- L3 cache: 8 MiB
- Instruction sets: AVX, FMA3, FMA4, F16C, SSE4.2
- No AVX2 or AVX-512 support

## Motherboard

- BIOSTAR TA970
- AMD RD9x0/RX980 chipset
- BIOS: American Megatrends 4.6.4
- BIOS date: August 7, 2014

## System Memory

- 24 GiB DDR3
- Two 4 GiB modules
- Two 8 GiB modules
- Firmware-reported speed: 800 MT/s
- Actual memory transfer rate requires verification
- Swap: 2 GiB

## Graphics Accelerator

- NVIDIA Quadro M4000
- Maxwell architecture (GM204)
- Compute capability: 5.2
- VRAM: 8192 MiB
- PCIe: Gen 2 x16 maximum reported
- Power limit: 120 W
- No tensor cores

## Storage

- Western Digital WD10EARS-00Y5B1
- 1 TB mechanical SATA hard drive

## Software Environment

- Ubuntu 24.04.5 LTS
- Linux kernel: 6.8.0-151-generic
- NVIDIA driver: 580.196.07
- CUDA toolkit directory: /usr/local/cuda-12.9
- CUDA compiler: 12.9.86
- Inference engine: llama.cpp
- Agentic framework: OpenClaw

## Design Constraints

The experimental platform intentionally uses legacy
commodity hardware.

The principal constraints are:

- Limited GPU memory
- Limited system memory bandwidth
- PCIe 2.0 connectivity
- Absence of modern CPU vector instructions
- Absence of GPU tensor cores
- Legacy CUDA architecture support
- Mechanical storage

## Research Objective

Investigate how software optimization, quantization,
hybrid CPU/GPU inference and agentic workflow design
can extend the useful computational life of obsolete
hardware.
