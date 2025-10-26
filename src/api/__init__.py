from pathlib import Path
import sys
root = Path(__file__).resolve().parents[2]
api_src = root / 'apps' / 'api' / 'src'
root_str = str(root)
api_str = str(api_src)
if root_str not in sys.path:
    sys.path.insert(0, root_str)
if api_str not in sys.path:
    sys.path.insert(0, api_str)
from main import app
