# Speculative_Execution

Educational CPU microarchitecture simulator with independent C++17 and Python implementations.

## Motivation

I wanted to understand how a CPU can get ahead of an unresolved branch without letting a wrong guess change the program's results.

## Problem Statement

Wrong-path work must be discarded while older valid instructions retire correctly.

## Project Objectives

Explore reorder buffers, branch recovery and ordered retirement.

## Architecture

```mermaid
flowchart LR
 Issue --> ROB --> Resolve --> Retire
```

Branch misprediction discards younger ROB entries; only retirement updates architectural state.

## Build and run

Clone the repository and run commands from its root. C++ requires CMake 3.16+ and a C++17 compiler; Python requires Python 3.10+ with no external dependencies.

### C++
```bash
cmake -S . -B build
cmake --build build
./build/simulator
```

### Python
```bash
python python/simulator.py
python python/test_model.py
```

## Layout
- cpp/main.cpp: standalone C++ model and example.
- python/simulator.py: reference model and example.
- python/test_model.py: deterministic assertion test.
- CMakeLists.txt: build configuration.
- docs/architecture.md: architecture notes.

## Configuration
Edit constructor arguments and example instructions in either implementation. The models are independent, not language bindings.

## Scope
Caller supplies predictions and results. No cycle timing, ISA decoding, memory, exceptions or integrated predictor. No compilation, test execution or hardware validation is claimed yet.
