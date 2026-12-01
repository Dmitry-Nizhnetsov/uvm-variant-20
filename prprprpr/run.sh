#!/bin/bash

echo "=== Stage 1 ==="
python src/assembler.py tests/test_prog.yaml out.bin --test
