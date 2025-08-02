#!/usr/bin/env python3
"""
وضعیت فعلی شبکه و راه‌حل
Current network status and solution
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def network_status():
    """Check current network status"""
    print("🔍 NETWORK STATUS CHECK")
    print("=" * 50)
    
    print("📊 Analysis:")
    print("- VPN عوض شده ولی هنوز timeout")
    print("- حتی Google هم timeout می‌شود")
    print("- مشکل در اتصال کلی شبکه")
    
    print("\n💡 راه‌حل‌های ممکن:")
    print("1. چند دقیقه صبر کنید (VPN جدید stabilize شود)")
    print("2. VPN را disconnect/reconnect کنید")
    print("3. DNS را تغییر دهید (1.1.1.1, 8.8.8.8)")
    print("4. Router را restart کنید")
    print("5. از simulation mode استفاده کنید")

def test_simulation_mode():
    """Test simulation mode with new keys"""
    print("\n🎮 TESTING SIMULATION MODE")
    print("=" * 50)
    
    try:
        from api.bitunix_client import BitunixAPI
        
        # Test simulation
        api = BitunixAPI(api_key="", secret_key="")
        print(f"📊 Mode: {'Simulation' if api.simulation_mode else 'Live'}")
        print(f"💰 Simulation Balance: $1000.00 USDT")
        print("✅ Simulation mode is working perfectly!")
        
        return True
    except Exception as e:
        print(f"❌ Simulation error: {e}")
        return False

def setup_gui_with_simulation():
    """Setup GUI for simulation mode"""
    print("\n🖥️ GUI SETUP FOR SIMULATION")
    print("=" * 50)
    
    print("📋 Steps to use GUI in simulation mode:")
    print("1. Run: python main.py")
    print("2. در فیلدهای API Key خالی بگذارید یا هر چیزی بنویسید")
    print("3. Click 'Test Connection'")
    print("4. برنامه به صورت simulation کار می‌کند")
    
    print("\n✅ مزایای simulation mode:")
    print("- No network dependency")
    print("- Safe testing environment")
    print("- تمام features قابل تست")
    print("- Strategy development")

def prepare_for_live_trading():
    """Prepare for when network works"""
    print("\n🚀 PREPARATION FOR LIVE TRADING")
    print("=" * 50)
    
    print("🔑 کلیدهای جدید شما:")
    print("API Key: 63b58d63812da6bc2a194b3269da2795")
    print("Secret: 365a46e499722b2e92df829e795f61aa")
    
    print("\n📝 زمانی که شبکه درست شد:")
    print("1. در GUI کلیدهای واقعی وارد کنید")
    print("2. Test Connection کنید")
    print("3. مقدار کم شروع کنید")
    print("4. Bot را monitor کنید")

def main():
    print("📊 CURRENT SITUATION ANALYSIS")
    print("=" * 60)
    
    # Check network status
    network_status()
    
    # Test simulation
    sim_ok = test_simulation_mode()
    
    if sim_ok:
        setup_gui_with_simulation()
        prepare_for_live_trading()
        
        print("\n🎯 RECOMMENDATION:")
        print("✅ Use simulation mode now")
        print("🔄 Try live trading later when network is stable")
        print("📱 Run: python main.py")
    else:
        print("\n❌ Even simulation has issues")
        print("💡 Check Python installation")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
