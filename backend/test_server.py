"""
Test script to check if the server can start
"""
import sys
import traceback

try:
    # Test imports
    print("Testing imports...")

    from fastapi import FastAPI
    print("✓ FastAPI imported")

    from api.routes import tts
    print("✓ tts routes imported")

    # Try to create the app
    print("\nTrying to start the app...")
    from main import app
    print("✓ App created successfully")

    print("\nAll imports successful!")

except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nFull traceback:")
    traceback.print_exc()