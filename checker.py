from web3 import Web3

ALCHEMY_API_KEY = "1UILBpqG1ZFLE4DlfTu6G"  
NETWORK = "sepolia" 

RPC_URL = f"https://eth-{NETWORK}.g.alchemy.com/v2/{ALCHEMY_API_KEY}"
web3 = Web3(Web3.HTTPProvider(RPC_URL))

if not web3.is_connected():
    print("❌ Gagal terhubung ke jaringan blockchain")
else:
    print(f"✅ Terhubung ke Ethereum {NETWORK}")

wallet_address = "0x943239468B0b82d383e484F4B6C2E4bE02c7FD92"  
# please change the wallet address with the wallet address you want to check

try:
    transaction_count = web3.eth.get_transaction_count(wallet_address)
    print(f"📬 Alamat: {wallet_address}")
    print(f"📊 Jumlah transaksi yang pernah dikirim: {transaction_count}")
except Exception as e:
    print(f"❌ Error: {e}")
