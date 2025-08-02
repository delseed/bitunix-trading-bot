#!/usr/bin/env python3
"""
Replit Setup Script
تنظیمات مخصوص Replit
"""
import os
import sys

def setup_replit_environment():
    """Setup environment for Replit"""
    print("🔧 Setting up Replit environment...")
    
    # Check if running on Replit
    if 'REPLIT_DB_URL' in os.environ:
        print("✅ Running on Replit detected")
        
        # Set display for GUI (if needed)
        os.environ['DISPLAY'] = ':0'
        
        # Add current directory to Python path
        current_dir = os.path.dirname(os.path.abspath(__file__))
        if current_dir not in sys.path:
            sys.path.insert(0, current_dir)
            
        # Add src directory to path
        src_dir = os.path.join(current_dir, 'src')
        if src_dir not in sys.path:
            sys.path.insert(0, src_dir)
            
        print("✅ Python paths configured")
        
        # Check for API keys in environment
        api_key = os.environ.get('BITUNIX_API_KEY')
        secret_key = os.environ.get('BITUNIX_SECRET_KEY')
        
        if api_key and secret_key:
            print("✅ API keys found in environment")
        else:
            print("⚠️ API keys not found in Replit Secrets")
            print("💡 Add BITUNIX_API_KEY and BITUNIX_SECRET_KEY to Secrets")
            
        return True
    else:
        print("⚠️ Not running on Replit")
        return False

def install_requirements():
    """Install required packages"""
    print("\n📦 Checking requirements...")
    
    try:
        import asyncio
        import aiohttp
        import pandas
        import numpy
        import tkinter
        print("✅ All required packages available")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("💡 Run: pip install -r requirements.txt")
        return False

def test_basic_functionality():
    """Test basic bot functionality"""
    print("\n🧪 Testing basic functionality...")
    
    try:
        # Test config import
        import config
        print("✅ Config loaded")
        
        # Test API client import
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from api.bitunix_client import BitunixAPI
        print("✅ API client imported")
        
        # Test creating API instance
        api = BitunixAPI()
        print(f"✅ API instance created (simulation: {api.simulation_mode})")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Bitunix Trading Bot - Replit Setup")
    print("=" * 40)
    
    # Setup environment
    replit_detected = setup_replit_environment()
    
    # Install requirements
    requirements_ok = install_requirements()
    
    # Test functionality
    functionality_ok = test_basic_functionality()
    
    print("\n" + "=" * 40)
    print("📋 Setup Summary:")
    print(f"🌐 Replit Environment: {'✅' if replit_detected else '❌'}")
    print(f"📦 Requirements: {'✅' if requirements_ok else '❌'}")
    print(f"🧪 Functionality: {'✅' if functionality_ok else '❌'}")
    
    if replit_detected and requirements_ok and functionality_ok:
        print("\n🎉 Setup completed successfully!")
        print("🚀 You can now run: python main.py")
    else:
        print("\n⚠️ Setup incomplete. Please fix the issues above.")
        
    return replit_detected and requirements_ok and functionality_ok

if __name__ == "__main__":
    success = main()
    if not success:
        input("\nPress Enter to exit...")
    sys.exit(0 if success else 1)
