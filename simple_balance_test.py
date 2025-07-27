#!/usr/bin/env python3
from src.api.bitunix_client import BitunixAPI

api_key = 'a605af7d5b14a55eaccb6f0327874409'
secret_key = '540c7b8f0d58d7aa506a28d6ff91131b'

api = BitunixAPI(api_key=api_key, secret_key=secret_key)
print('Testing balance with fixed signature...')

balance_result = api.sync_get_balance()
print(f'Code: {balance_result.get("code")}')
print(f'Message: {balance_result.get("msg")}')

if balance_result.get('code') == 0:
    print('✅ SUCCESS! Signature fixed!')
    data = balance_result.get('data', {})
    available = data.get('available', '0')
    print(f'Balance: {available} USDT')
elif balance_result.get('code') == 10007:
    print('❌ Still signature error')
else:
    print('⚠️ Other error')
