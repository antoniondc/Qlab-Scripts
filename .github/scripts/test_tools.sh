#!/bin/bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

case "${1:-all}" in
  all)
    result=0
    for suite in manager remote logger exchange utilities compare; do
      bash "$0" "$suite" || result=1
    done
    exit "$result"
    ;;
  manager)
    for test in .tests/apps/manager/*.sh; do bash "$test"; done
    ;;
  remote)
    cd Tools/QLabRemote
    PYTHONPATH=Engine python3 -m unittest discover -s "../../.tests/apps/$1" -p 'test_*.py' -v
    python3 "../../.tests/apps/$1"/teste_ponte.py
    for test in "../../.tests/apps/$1"/test_*.js; do node "$test"; done
    ;;
  logger)
    cd Tools/QLabLogger
    PYTHONPATH=Engine python3 -m unittest discover -s "../../.tests/apps/$1" -p 'test_*.py' -v
    ;;
  exchange)
    cd Tools/QLabExchange
    export PYTHONPATH=Engine
    python3 "../../.tests/apps/$1"/test_settings.py
    if [[ -f 'Modelos locais/5.0.qlab5' ]]; then
      python3 "../../.tests/apps/$1"/test_50.py
    else
      echo '::notice::Exchange 5.0 test requires a local 5.0 template'
    fi
    if [[ -f 'Modelos locais/Default v3.cues' ]]; then
      python3 "../../.tests/apps/$1"/test_v3.py
      python3 "../../.tests/apps/$1"/test_matrix.py 'Modelos locais/Default v3.cues' '../../Templates/Default v4.qlab4' '../../Templates/Default v5.qlab5'
    else
      echo '::notice::Exchange v3 and matrix tests require a local v3 template'
    fi
    ;;
  utilities)
    for test in .tests/applescript/*.sh; do bash "$test"; done
    python3 -m unittest discover -s .tests/applescript -p 'test_*.py' -v
    ;;
  compare)
    python3 -m unittest discover -s .tests/applescript/Compare -v
    ;;
  *)
    echo "Unknown suite: $1" >&2
    exit 2
    ;;
esac
