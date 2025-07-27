import os
import sys
from dotenv import load_dotenv
from config import GUI_UPDATE_INTERVAL, GUI_WINDOW_TITLE, GUI_WINDOW_SIZE
from src.gui.main_window import MainWindow

load_dotenv()

def main():
    """Entry point for the trading bot application"""
    try:
        # Initialize GUI
        gui = MainWindow()
        gui.window.title(GUI_WINDOW_TITLE)
        gui.window.geometry(GUI_WINDOW_SIZE)

        # Show window and start GUI
        print("🚀 Starting CryptoScalper AI GUI...")
        print("📝 Note: API is currently in simulation mode for testing")
        print("✅ You can now test the connection with any API keys to see the GUI features")
        gui.run()
        
    except Exception as e:
        print(f"Error starting application: {e}")
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == '__main__':
    main()
