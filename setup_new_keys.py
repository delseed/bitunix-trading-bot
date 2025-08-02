#!/usr/bin/env python3
"""
تنظیم API Keys جدید در برنامه اصلی
Setup new API keys in main application
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def update_config_with_new_keys():
    """Update main application with new API keys"""
    print("🔧 Setting up new API keys...")
    print("=" * 40)
    
    # New API credentials
    api_key = "63b58d63812da6bc2a194b3269da2795"
    secret_key = "365a46e499722b2e92df829e795f61aa"
    
    print(f"🔑 New API Key: {api_key[:8]}...{api_key[-8:]}")
    print(f"🔐 New Secret: {secret_key[:8]}...{secret_key[-8:]}")
    
    # Create .env file with new credentials
    env_content = f"""# Bitunix API Configuration
API_KEY={api_key}
SECRET_KEY={secret_key}
BITUNIX_API_KEY={api_key}
BITUNIX_SECRET_KEY={secret_key}

# Trading Configuration
RISK_PERCENTAGE=1.0
DEFAULT_SYMBOL=BTCUSDT
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ .env file created with new API keys")
    
    # Test with the GUI using new keys
    print("\n🖥️ Testing with GUI...")
    try:
        from gui.main_window import MainWindow
        
        print("✅ GUI module imported successfully")
        print("🎯 You can now run the main application with:")
        print("   python main.py")
        print("\n💡 In the GUI:")
        print("   1. Enter your API keys in the fields")
        print("   2. Click 'Test Connection'")
        print("   3. Enable/disable auto trading as needed")
        
        return True
        
    except Exception as e:
        print(f"❌ GUI import error: {e}")
        return False

def test_api_with_new_keys():
    """Test API client with new keys"""
    print("\n🔧 Testing API client with new keys...")
    
    try:
        from api.bitunix_client import BitunixAPI
        
        # Test in simulation mode first
        print("🎮 Testing in Simulation Mode...")
        api_sim = BitunixAPI(api_key="", secret_key="")
        print(f"📊 Simulation mode: {api_sim.simulation_mode}")
        
        # Test with real keys
        print("\n🔴 Testing with Real Keys...")
        api_real = BitunixAPI(
            api_key="63b58d63812da6bc2a194b3269da2795",
            secret_key="365a46e499722b2e92df829e795f61aa"
        )
        print(f"📊 Live mode: {not api_real.simulation_mode}")
        print(f"🌐 Base URL: {api_real.base_url}")
        
        print("✅ API client configured successfully")
        return True
        
    except Exception as e:
        print(f"❌ API test error: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 New API Keys Setup")
    print("=" * 60)
    
    # Step 1: Update configuration
    config_ok = update_config_with_new_keys()
    
    # Step 2: Test API
    api_ok = test_api_with_new_keys()
    
    if config_ok and api_ok:
        print("\n🎉 Setup completed successfully!")
        print("\n📋 Next steps:")
        print("1. Run: python main.py")
        print("2. In GUI, enter your API keys")
        print("3. Test connection")
        print("4. Start trading (with VPN if needed)")
        
        print("\n⚠️ Important:")
        print("- Use VPN for live trading")
        print("- Start with small amounts")
        print("- Monitor the bot carefully")
        
    else:
        print("\n❌ Setup had some issues")
        print("💡 You can still use simulation mode")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
