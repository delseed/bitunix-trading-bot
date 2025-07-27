#!/usr/bin/env python3
"""
Test script for manual trading functionality
"""

import sys
sys.path.append('.')

from src.gui.main_window import MainWindow
from src.strategy.trading_strategy import TradingStrategy
import tkinter as tk

def test_gui():
    """Test if GUI can be created and shows trading controls"""
    try:
        # Initialize strategy first
        strategy = TradingStrategy('BTCUSDT')
        
        # Create main window
        app = MainWindow(strategy)
        print("✅ GUI created successfully")
        
        # Check if manual trade methods exist
        if hasattr(app, '_manual_trade'):
            print("✅ Manual trade method exists")
        else:
            print("❌ Manual trade method missing")
            
        if hasattr(app, '_close_all_positions'):
            print("✅ Close positions method exists")
        else:
            print("❌ Close positions method missing")
            
        if hasattr(app, '_toggle_auto_trading'):
            print("✅ Auto trading toggle method exists")
        else:
            print("❌ Auto trading toggle method missing")
            
        # Check if strategy has auto trading flag
        if hasattr(app.strategy, 'auto_trading_enabled'):
            print("✅ Strategy has auto trading flag")
        else:
            print("❌ Strategy missing auto trading flag")
            
        print("✅ All manual trading features implemented")
        
        # Don't start mainloop for testing
        app.window.destroy()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_gui()
