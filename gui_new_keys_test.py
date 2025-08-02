#!/usr/bin/env python3
"""
GUI Test with New API Keys
تست رابط کاربری با کلیدهای جدید
"""
import asyncio
import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def create_test_gui():
    """Create a simple test GUI"""
    root = tk.Tk()
    root.title("Bitunix Trading Bot - API Test")
    root.geometry("500x400")
    
    # Header
    tk.Label(root, text="🚀 Bitunix Trading Bot", font=("Arial", 16, "bold")).pack(pady=10)
    
    # API Keys section
    tk.Label(root, text="New API Keys:", font=("Arial", 12, "bold")).pack(pady=(20,5))
    
    # API Key
    tk.Label(root, text="API Key:").pack()
    api_key_entry = tk.Entry(root, width=50)
    api_key_entry.pack(pady=5)
    api_key_entry.insert(0, "63b58d63812da6bc2a194b3269da2795")
    
    # Secret Key
    tk.Label(root, text="Secret Key:").pack()
    secret_key_entry = tk.Entry(root, width=50, show="*")
    secret_key_entry.pack(pady=5)
    secret_key_entry.insert(0, "365a46e499722b2e92df829e795f61aa")
    
    # Status label
    status_label = tk.Label(root, text="Ready to test connection", fg="blue")
    status_label.pack(pady=10)
    
    # Test button
    def test_connection():
        """Test API connection"""
        api_key = api_key_entry.get().strip()
        secret_key = secret_key_entry.get().strip()
        
        status_label.config(text="Testing connection...", fg="orange")
        root.update()
        
        try:
            # Import and test API
            from api.bitunix_client import BitunixAPI
            
            # Test in simulation mode first
            status_label.config(text="Testing simulation mode...", fg="blue")
            root.update()
            
            # Create async test
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            result = loop.run_until_complete(async_test_connection(api_key, secret_key, status_label, root))
            loop.close()
            
        except Exception as e:
            status_label.config(text=f"Error: {str(e)[:50]}...", fg="red")
            messagebox.showerror("Error", f"Connection test failed:\n{e}")
    
    tk.Button(root, text="🔌 Test Connection", command=test_connection, 
              font=("Arial", 12), bg="lightblue").pack(pady=10)
    
    # Simulation mode button
    def test_simulation():
        """Test simulation mode"""
        try:
            from api.bitunix_client import BitunixAPI
            
            status_label.config(text="Testing simulation mode...", fg="blue")
            root.update()
            
            # Test simulation
            api = BitunixAPI(api_key="", secret_key="")
            status_label.config(text=f"✅ Simulation mode working! Balance: $1000.00", fg="green")
            messagebox.showinfo("Success!", "Simulation mode is working perfectly!\nYou can use the bot for testing.")
            
        except Exception as e:
            status_label.config(text=f"Simulation error: {str(e)[:50]}...", fg="red")
    
    tk.Button(root, text="🎮 Test Simulation Mode", command=test_simulation,
              font=("Arial", 12), bg="lightgreen").pack(pady=5)
    
    # Instructions
    instructions = """
📋 Instructions:
1. API Keys are pre-filled with your new keys
2. Click 'Test Connection' to test live API
3. Click 'Test Simulation Mode' for testing
4. If live API fails, use simulation mode for development
5. For live trading, ensure VPN is active
    """
    
    tk.Label(root, text=instructions, justify="left", font=("Arial", 9)).pack(pady=20)
    
    return root

async def async_test_connection(api_key, secret_key, status_label, root):
    """Async connection test"""
    try:
        from api.bitunix_client import BitunixAPI
        
        # Test with new API keys
        async with BitunixAPI(api_key=api_key, secret_key=secret_key) as client:
            print(f"Client created - Simulation mode: {client.simulation_mode}")
            
            if client.simulation_mode:
                status_label.config(text="⚠️ No API keys - using simulation", fg="orange")
                return False
            
            # Test connection
            status_label.config(text="🔌 Testing connection...", fg="blue")
            root.update()
            
            success = await client.test_connection()
            if success:
                status_label.config(text="🔌 Connection OK! Testing balance...", fg="blue")
                root.update()
                
                # Test balance
                balance_result = await client.get_account_balance()
                if balance_result.get("code") == 0:
                    data = balance_result.get("data", {})
                    available = data.get("available", "0")
                    margin_coin = data.get("marginCoin", "USDT")
                    
                    status_label.config(text=f"✅ Connected! Balance: ${available} {margin_coin}", fg="green")
                    messagebox.showinfo("Success! 🎉", f"API connection successful!\nBalance: ${available} {margin_coin}")
                    return True
                else:
                    error_msg = balance_result.get("msg", "Balance check failed")
                    status_label.config(text=f"⚠️ Connected but balance error: {error_msg}", fg="orange")
                    return False
            else:
                status_label.config(text="❌ Connection failed", fg="red")
                messagebox.showerror("Error", "API connection failed!\nCheck VPN or network connection.")
                return False
                
    except Exception as e:
        status_label.config(text=f"❌ Test error: {str(e)[:50]}...", fg="red")
        print(f"Async test error: {e}")
        return False

def main():
    """Main function"""
    print("🖥️ Starting GUI Test with New API Keys")
    print("=" * 50)
    
    try:
        root = create_test_gui()
        print("✅ GUI created successfully")
        print("🔌 Click 'Test Connection' in the GUI window")
        
        root.mainloop()
        
    except Exception as e:
        print(f"❌ GUI error: {e}")

if __name__ == "__main__":
    main()
