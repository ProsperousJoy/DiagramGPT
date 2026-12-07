#!/usr/bin/env bash
# Downloads the freely available specs into books/ (not committed; see books/README.md).
set -euo pipefail
cd "$(dirname "$0")/../books"
dl() { [ -f "$2" ] && echo "have $2" || { echo "get  $2"; curl -fsSL --retry 3 -o "$2" "$1"; }; }
dl https://www.omg.org/spec/BPMN/2.0.2/PDF            BPMN-2.0.2.pdf
dl https://www.omg.org/spec/UML/2.5.1/PDF             UML-2.5.1.pdf
echo "ArchiMate 3.2 and TOGAF 10 need a free Open Group login: see books/README.md"
