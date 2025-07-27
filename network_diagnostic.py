#!/usr/bin/env python3
"""
تست مستقیم HTTP برای شناسایی مشکل شبکه
Direct HTTP test to identify network issue
"""
import asyncio
import aiohttp
import ssl
import time

async def direct_http_test():
    """Direct HTTP test to Bitunix API"""
    print("=== Direct HTTP Test ===")
    
    # Test different SSL configurations
    ssl_contexts = [
        None,  # Default
        ssl.create_default_context(),  # Explicit default
        False  # No SSL verification (testing only)
    ]
    
    ssl_names = ["Default SSL", "Explicit SSL", "No SSL Verification"]
    
    for i, ssl_context in enumerate(ssl_contexts):
        print(f"\n🔧 Testing with {ssl_names[i]}...")
        
        try:
            timeout = aiohttp.ClientTimeout(total=15, connect=5)
            
            async with aiohttp.ClientSession(timeout=timeout) as session:
                
                # Test 1: Simple GET to public endpoint
                url = "https://fapi.bitunix.com/api/v1/futures/market/tickers"
                params = {"symbols": "BTCUSDT"}
                
                start_time = time.time()
                
                print(f"📡 Connecting to: {url}")
                
                async with session.get(url, params=params, ssl=ssl_context) as response:
                    end_time = time.time()
                    
                    print(f"📊 Response Status: {response.status}")
                    print(f"⏱️  Response Time: {(end_time - start_time)*1000:.2f}ms")
                    
                    if response.status == 200:
                        text = await response.text()
                        print(f"📄 Response Length: {len(text)} chars")
                        print(f"📄 Response Preview: {text[:200]}...")
                        
                        # Try to parse JSON
                        try:
                            import json
                            data = json.loads(text)
                            print(f"✅ JSON parsed successfully - Code: {data.get('code')}")
                            return True
                        except json.JSONDecodeError as e:
                            print(f"❌ JSON parsing failed: {e}")
                    else:
                        print(f"❌ HTTP Error: {response.status}")
                        text = await response.text()
                        print(f"❌ Error Response: {text}")
                        
        except asyncio.TimeoutError:
            print("⏰ Timeout error")
        except aiohttp.ClientConnectorError as e:
            print(f"🔌 Connection error: {e}")
        except aiohttp.ClientSSLError as e:
            print(f"🔒 SSL error: {e}")
        except Exception as e:
            print(f"❌ General error: {e}")
    
    return False

async def dns_test():
    """Test DNS resolution"""
    print("\n=== DNS Resolution Test ===")
    
    try:
        import socket
        
        hostname = "fapi.bitunix.com"
        print(f"🔍 Resolving {hostname}...")
        
        start_time = time.time()
        ip_addresses = socket.gethostbyname_ex(hostname)
        end_time = time.time()
        
        print(f"✅ DNS Resolution successful in {(end_time - start_time)*1000:.2f}ms")
        print(f"📍 IP Addresses: {ip_addresses[2]}")
        
        return True
        
    except socket.gaierror as e:
        print(f"❌ DNS Resolution failed: {e}")
        return False
    except Exception as e:
        print(f"❌ DNS test error: {e}")
        return False

async def ping_test():
    """Test basic connectivity"""
    print("\n=== Connectivity Test ===")
    
    try:
        import subprocess
        
        hostname = "fapi.bitunix.com"
        print(f"🏓 Pinging {hostname}...")
        
        # Windows ping command
        result = subprocess.run(
            ["ping", "-n", "3", hostname], 
            capture_output=True, 
            text=True, 
            timeout=10
        )
        
        if result.returncode == 0:
            print("✅ Ping successful")
            print(f"📊 Ping output:\n{result.stdout}")
            return True
        else:
            print("❌ Ping failed")
            print(f"❌ Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Ping timeout")
        return False
    except Exception as e:
        print(f"❌ Ping error: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Starting Network Diagnostic Tests...")
    
    try:
        # Test 1: DNS
        dns_ok = asyncio.run(dns_test())
        
        # Test 2: Ping
        ping_ok = asyncio.run(ping_test())
        
        # Test 3: HTTP
        http_ok = asyncio.run(direct_http_test())
        
        print("\n" + "="*50)
        print("📋 DIAGNOSTIC SUMMARY")
        print("="*50)
        print(f"🔍 DNS Resolution: {'✅ OK' if dns_ok else '❌ FAILED'}")
        print(f"🏓 Ping Test: {'✅ OK' if ping_ok else '❌ FAILED'}")
        print(f"🌐 HTTP Test: {'✅ OK' if http_ok else '❌ FAILED'}")
        
        if dns_ok and ping_ok and http_ok:
            print("\n🎉 ALL NETWORK TESTS PASSED!")
            print("🔧 Problem might be in API client logic")
        elif dns_ok and ping_ok:
            print("\n🔶 BASIC CONNECTIVITY OK, HTTP ISSUES")
            print("🔧 Problem might be SSL, headers, or API format")
        elif dns_ok:
            print("\n🔴 DNS OK BUT CONNECTION ISSUES")
            print("🔧 Firewall or routing problems")
        else:
            print("\n🚨 FUNDAMENTAL NETWORK ISSUES")
            print("🔧 DNS or internet connectivity problems")
        
    except Exception as e:
        print(f"❌ Main error: {e}")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
