from pathlib import Path
import sys

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from common.config_loader import ConfigLoader

config = ConfigLoader.load("dev")

print("=" * 60)
print("PROJECT CONFIGURATION")
print("=" * 60)

for key, value in config.items():
    print(f"{key:30}: {value}")