#!/bin/bash
# Build of the first program (fpNx.c).
# Run from the folder f10-lower. Writes check/bin/fp5xc, fp6xc, fp7xc. Flags recorded here are the ones used for check/expected/.
set -e
mkdir -p check/bin
clang -O2 -Wall -DN=5 -o check/bin/fp5xc check/fpNx.c -lm
clang -O2 -Wall -DN=6 -o check/bin/fp6xc check/fpNx.c -lm
clang -O2 -Wall -DN=7 -o check/bin/fp7xc check/fpNx.c -lm
echo "BUILD OK $(clang --version | head -1)"
