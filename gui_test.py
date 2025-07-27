#!/usr/bin/env python3
"""
GUI Connection Test
تست اتصال رابط کاربری
"""
import asyncio
import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_gui_connection():
    """Test the GUI connection functionality"""
    
    try:
        # Create a simple test window
        root = tk.Tk()
        root.title("Connection Test - تست اتصال")
        root.geometry("400x350")
        
        # Test API import
        try:
            from api.bitunix_client import BitunixAPI
            api_status = "✅ API client ready"
        except Exception as e:
            api_status = f"❌ API import failed: {e}"
        
        # Create test interface
        tk.Label(root, text="🔧 Bitunix Trading Bot Test", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(root, text=api_status, font=("Arial", 12)).pack(pady=5)
        
        # API credentials inputs
        tk.Label(root, text="API Key:", font=("Arial", 10)).pack()
        api_key_entry = tk.Entry(root, width=50, show="*")
        api_key_entry.pack(pady=2)
        api_key_entry.insert(0, "a605af7d5b14a55eaccb6f0327874409")
        
        tk.Label(root, text="Secret Key:", font=("Arial", 10)).pack()
        secret_entry = tk.Entry(root, width=50, show="*")
        secret_entry.pack(pady=2)
        secret_entry.insert(0, "540c7b8f0d58d7aa506a28d6ff91131b")
        
        # Status label
        status_label = tk.Label(root, text="⏳ Ready to test...", font=("Arial", 12))
        status_label.pack(pady=10)
        
        async def test_connection():
            """Test API connection"""
            try:
                status_label.config(text="🔄 Testing connection...", fg="blue")
                root.update()
                
                api_key = api_key_entry.get().strip()
                secret_key = secret_entry.get().strip()
                
                if not api_key or not secret_key:
                    status_label.config(text="❌ Please enter API credentials", fg="red")
                    return
                
                # Create API client
                async with BitunixAPI(api_key=api_key, secret_key=secret_key) as client:
                    print(f"Client created - Simulation: {client.simulation_mode}")
                    
                    # Test connection
                    success = await client.test_connection()
                    
                    if success:
                        # Test balance
                        balance_result = await client.get_account_balance()
                        
                        if balance_result.get("code") == 0:
                            data = balance_result.get("data", {})
                            available = data.get("available", "0")
                            margin_coin = data.get("marginCoin", "USDT")
                            
                            status_label.config(text=f"✅ Connected! Balance: ${available} {margin_coin}", fg="green")
                            messagebox.showinfo("Success! موفقیت!", f"API connection successful!\nBalance: ${available} {margin_coin}")
                        else:
                            error_msg = balance_result.get("msg", "Balance check failed")
                            status_label.config(text=f"⚠️ Connected but balance error: {error_msg}", fg="orange")
                    else:
                        status_label.config(text="❌ Connection failed", fg="red")
                        messagebox.showerror("Error خطا", "API connection failed!")
                        
            except Exception as e:
                status_label.config(text=f"❌ Error: {str(e)}", fg="red")
                messagebox.showerror("Error خطا", f"Connection test failed:\n{e}")
        
        def run_test():
            """Run the async test"""
            try:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                loop.run_until_complete(test_connection())
                loop.close()
            except Exception as e:
                status_label.config(text=f"❌ Test error: {e}", fg="red")
        
        # Test button
        test_btn = tk.Button(root, text="🔌 Test Connection - تست اتصال", 
                            command=run_test, font=("Arial", 12, "bold"),
                            bg="lightblue", pady=5)
        test_btn.pack(pady=10)
        
        # Instructions
        tk.Label(root, text="Instructions دستورالعمل:", font=("Arial", 10, "bold")).pack(pady=(10,0))
        tk.Label(root, text="1. Enter your Bitunix API credentials", font=("Arial", 9)).pack()
        tk.Label(root, text="2. Click 'Test Connection' button", font=("Arial", 9)).pack()
        tk.Label(root, text="3. Check the status message", font=("Arial", 9)).pack()
        
        print("🚀 Test GUI started...")
        print("📝 Enter your API credentials and click 'Test Connection'")
        
        root.mainloop()
        
    except Exception as e:
        print(f"❌ GUI test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_gui_connection()
    
    if __name__ == '__main__':
        main()
        
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Installing missing dependencies...")
    os.system("pip install -r requirements.txt")
    print("Please run again after installation.")
    input("Press Enter to exit...")
except Exception as e:
    print(f"❌ Error: {e}")
    input("Press Enter to exit...")
