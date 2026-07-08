from pathlib import Path
import sys

# Make sure Railway can import the local app/ package.
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.bot import main

if __name__ == "__main__":
    main()
