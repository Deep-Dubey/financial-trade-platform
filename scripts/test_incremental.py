from pathlib import Path
import sys

# ==========================================================
# Add Project Root
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))

# ==========================================================
# Imports
# ==========================================================

from spark.incremental import IncrementalLoader

# ==========================================================
# Test
# ==========================================================

loader = IncrementalLoader()

print("=" * 60)
print("Processed Files")
print("=" * 60)

print(loader.get_processed_files())

print()

print("=" * 60)
print("New Files")
print("=" * 60)

for file in loader.get_new_trade_files():

    print(file.name)