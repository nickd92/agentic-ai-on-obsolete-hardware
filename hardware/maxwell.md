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
- Memory clock: 800 MHz
- Effective transfer rate: DDR3-1600 (1600 MT/s)
- Theoretical dual-channel bandwidth: 25.6 GB/s
- SMBIOS incorrectly reports 800 MT/s

### Memory Frequency Verification

The actual configured frequency was verified on
December 2, 2026, by reading the AMD Family 15h
DRAM Configuration High register:

    sudo setpci -s 00:18.2 94.L

Register value: 0x0f598892

- MemClkFreq (bits 4:0): 0x12
- MemClkFreqVal (bit 7): 1

According to AMD's Family 15h Models 00h-0Fh
BIOS and Kernel Developer's Guide, this corresponds
to an 800 MHz clock and DDR3-1600 operation.

The selected DRAM controller was verified.
Actual sustained memory bandwidth has not been
measured.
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
