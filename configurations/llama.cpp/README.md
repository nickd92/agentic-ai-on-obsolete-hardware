# llama.cpp Build Environment

Recorded December 2, 2026.

## Gemma 4 Reference Build

- Version: 0.4.1-dev
- Build: 642
- Commit: 7cf1c54a96d4e950ffa614b94babf762803a8de7
- Commit date: September 14, 2026
- CUDA toolkit: 12.9.86
- CUDA architecture: SM 5.2
- GCC/G++: 13.3.0
- CMake: 3.28.3
- Build type: Release

## Important Build Settings

- GGML_CUDA=ON
- GGML_NATIVE=ON
- GGML_CUDA_FA=ON
- GGML_CUDA_GRAPHS=ON
- GGML_CPU_REPACK=ON
- GGML_OPENMP=ON
- CMAKE_CUDA_ARCHITECTURES=52

The captured CMake configuration is available in
gemma4-cmake.txt.

## Verified CPU Optimization

The actual ggml-cpu compiler flags include:

- -O3
- -DNDEBUG
- -march=native
- -fopenmp

GCC 13.3.0 resolves native compilation on the
AMD FX-8300 to:

- Architecture: bdver2 (Piledriver)
- Tuning: bdver2
- AVX: enabled
- FMA3: enabled
- FMA4: enabled
- F16C: enabled
- SSE4.1: enabled
- SSE4.2: enabled
- SSE4a: enabled
- AVX2: disabled

Although individual instruction-set options appear
disabled in the CMake cache, native compilation
enables the supported CPU instructions.

This was verified using GCC target diagnostics
and the actual ggml-cpu generated build flags.
Kernel-level utilization of these instructions
has not been independently measured.

The existing reference installation will be preserved
when testing newer llama.cpp revisions and models.

## Source

https://github.com/ggml-org/llama.cpp
