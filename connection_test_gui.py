#!/usr/bin/env python3
"""
Simple Connection Test for Bitunix API
تست ساده اتصال API بیتونیکس
"""
import asyncio
import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main test function"""
    try:
        # Test API import
        try:
            from api.bitunix_client import BitunixAPI
            api_ready = True
            api_status = "✅ API client ready"
        except Exception as e:
            api_ready = False
            api_status = f"❌ API import failed: {e}"
        
        # Create test window
        root = tk.Tk()
        root.title("🔧 Bitunix Connection Test")
        root.geometry("500x400")
        root.configure(bg='white')
        
        # Header
        header = tk.Frame(root, bg='lightblue', height=60)
        header.pack(fill='x', pady=(0,10))
        
        tk.Label(header, text="🚀 Bitunix Trading Bot", 
                font=("Arial", 18, "bold"), bg='lightblue').pack(pady=15)
        
        # Status
        tk.Label(root, text=api_status, font=("Arial", 12), bg='white').pack(pady=5)
        
        if not api_ready:
            tk.Label(root, text="❌ Cannot test - API not available", 
                    font=("Arial", 12), fg='red', bg='white').pack(pady=20)
            tk.Button(root, text="Exit", command=root.quit, 
                     font=("Arial", 12)).pack(pady=10)
            root.mainloop()
            return
        
        # Credentials frame
        cred_frame = tk.Frame(root, bg='white')
        cred_frame.pack(pady=10, padx=20, fill='x')
        
        tk.Label(cred_frame, text="API Credentials:", 
                font=("Arial", 12, "bold"), bg='white').pack(anchor='w')
        
        tk.Label(cred_frame, text="API Key:", font=("Arial", 10), bg='white').pack(anchor='w')
        api_key_entry = tk.Entry(cred_frame, width=60, show="*")
        api_key_entry.pack(fill='x', pady=2)
        api_key_entry.insert(0, "a605af7d5b14a55eaccb6f0327874409")
        
        tk.Label(cred_frame, text="Secret Key:", font=("Arial", 10), bg='white').pack(anchor='w')
        secret_entry = tk.Entry(cred_frame, width=60, show="*")
        secret_entry.pack(fill='x', pady=2)
        secret_entry.insert(0, "540c7b8f0d58d7aa506a28d6ff91131b")
        
        # Status label
        status_label = tk.Label(root, text="⏳ Ready to test connection...", 
                               font=("Arial", 12), bg='white', fg='blue')
        status_label.pack(pady=15)
        
        # Test function
        def test_connection():
            """Test the API connection"""
            try:
                status_label.config(text="🔄 Testing connection...", fg="blue")
                root.update()
                
                api_key = api_key_entry.get().strip()
                secret_key = secret_entry.get().strip()
                
                if not api_key or not secret_key:
                    status_label.config(text="❌ Please enter API credentials", fg="red")
                    return
                
                # Run async test
                result = asyncio.run(async_test(api_key, secret_key, status_label, root))
                
            except Exception as e:
                status_label.config(text=f"❌ Test error: {str(e)[:50]}...", fg="red")
                print(f"Test error: {e}")
        
        async def async_test(api_key, secret_key, status_label, root):
            """Async connection test"""
            try:
                # Create API client
                async with BitunixAPI(api_key=api_key, secret_key=secret_key) as client:
                    print(f"🔧 Client created - Simulation mode: {client.simulation_mode}")
                    
                    # Test connection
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
                            
                            status_label.config(
                                text=f"✅ SUCCESS! Balance: ${available} {margin_coin}", 
                                fg="green"
                            )
                            
                            messagebox.showinfo(
                                "🎉 Connection Successful!", 
                                f"✅ API connection works!\n\n"
                                f"💰 Account Balance: ${available} {margin_coin}\n"
                                f"🔧 Mode: {'Simulation' if client.simulation_mode else 'Live Trading'}\n\n"
                                f"🚀 You can now use the main trading bot!"
                            )
                        else:
                            error_msg = balance_result.get("msg", "Unknown error")
                            status_label.config(
                                text=f"⚠️ Connected but balance error: {error_msg[:30]}...", 
                                fg="orange"
                            )
                    else:
                        status_label.config(text="❌ Connection failed - Check credentials", fg="red")
                        messagebox.showerror("Connection Failed", 
                                           "❌ Could not connect to Bitunix API.\n\n"
                                           "Please check:\n"
                                           "• API Key is correct\n"
                                           "• Secret Key is correct\n"
                                           "• Internet connection\n"
                                           "• API permissions")
                        
            except Exception as e:
                status_label.config(text=f"❌ Error: {str(e)[:40]}...", fg="red")
                messagebox.showerror("Test Error", f"❌ Connection test failed:\n\n{e}")
        
        # Buttons frame
        btn_frame = tk.Frame(root, bg='white')
        btn_frame.pack(pady=20)
        
        test_btn = tk.Button(btn_frame, text="🔌 Test Connection", 
                            command=test_connection, 
                            font=("Arial", 14, "bold"),
                            bg="lightgreen", fg="darkgreen",
                            padx=20, pady=10)
        test_btn.pack(side='left', padx=5)
        
        exit_btn = tk.Button(btn_frame, text="❌ Exit", 
                            command=root.quit,
                            font=("Arial", 12),
                            bg="lightcoral", fg="darkred",
                            padx=20, pady=10)
        exit_btn.pack(side='left', padx=5)
        
        # Instructions
        inst_frame = tk.Frame(root, bg='lightgray')
        inst_frame.pack(fill='x', side='bottom', pady=(10,0))
        
        tk.Label(inst_frame, text="📋 Instructions:", 
                font=("Arial", 10, "bold"), bg='lightgray').pack()
        tk.Label(inst_frame, text="1. Your API credentials are pre-filled", 
                font=("Arial", 9), bg='lightgray').pack()
        tk.Label(inst_frame, text="2. Click 'Test Connection' to verify API access", 
                font=("Arial", 9), bg='lightgray').pack()
        tk.Label(inst_frame, text="3. If successful, you can run the main bot", 
                font=("Arial", 9), bg='lightgray').pack()
        
        print("🚀 Connection test GUI started...")
        print("📝 Click 'Test Connection' to verify your API credentials")
        
        root.mainloop()
        
    except Exception as e:
        print(f"❌ GUI test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
