from pathlib import Path
import sys

# torna a pasta 'src' importável durante os testes
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))