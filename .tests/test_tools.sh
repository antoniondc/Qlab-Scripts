#!/bin/bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
for tool in QLabRemote QLabLogger; do
  (cd "Tools/$tool" && PYTHONPATH=Engine python3 -m unittest discover -s Tests -p 'test_*.py' -v)
done
(
  cd Tools/QLabRemote
  python3 Tests/teste_ponte.py
  for test in Tests/test_*.js; do node "$test"; done
)
(
  cd Tools/QLabExchange
  export PYTHONPATH=Engine
  python3 Tests/test_settings.py
  if [[ -f 'Modelos locais/5.0.qlab5' ]]; then
    python3 Tests/test_50.py
  else
    echo '::notice::Exchange 5.0 test requires a local 5.0 template'
  fi
  if [[ -f 'Modelos locais/Default v3.cues' ]]; then
    python3 Tests/test_v3.py
    python3 Tests/test_matrix.py 'Modelos locais/Default v3.cues' '../../Templates/Default v4.qlab4' '../../Templates/Default v5.qlab5'
  else
    echo '::notice::Exchange v3 and matrix tests require a local v3 template'
  fi
)
python3 -m unittest discover -s Tools/Tests -p 'test_*.py' -v
python3 -m unittest discover -s Tools/Tests/Compare -v
