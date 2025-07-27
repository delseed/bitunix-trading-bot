#!/usr/bin/env python3
import sys
import os
print("Starting test...")

# Add the src directory to the path  
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
print("Path added")

try:
    from api.bitunix_client import BitunixAPI
    print("Import successful")
except Exception as e:
    print(f"Import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("Testing basic initialization...")
try:
    client = BitunixAPI()
    print(f"Client created successfully - simulation mode: {client.simulation_mode}")
except Exception as e:
    print(f"Client creation failed: {e}")
    import traceback
    traceback.print_exc()
