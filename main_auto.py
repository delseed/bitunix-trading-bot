#!/usr/bin/env python3
"""
Main entry point for Replit deployment
نقطه ورود اصلی برای استقرار در Replit
"""
import os
import sys

# Check if running on Replit
if 'REPLIT_DB_URL' in os.environ:
    print("🌐 Replit environment detected")
    print("🚀 Starting web-based trading bot...")
    
    # Import and run the web version
    try:
        import main_replit
    except ImportError as e:
        print(f"❌ Error importing web version: {e}")
        print("💡 Make sure all files are uploaded correctly")
        sys.exit(1)
else:
    print("🖥️ Local environment detected")
    print("🚀 Starting desktop version...")
    
    # Import and run the desktop version
    try:
        import main
    except ImportError as e:
        print(f"❌ Error importing desktop version: {e}")
        print("💡 Make sure all files are present")
        sys.exit(1)
