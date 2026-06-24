
import os, requests
API_KEY=os.getenv("TWELVEDATA_API_KEY","YOUR_API_KEY")

def get_xauusd():
    url=f"https://api.twelvedata.com/price?symbol=XAU/USD&apikey={API_KEY}"
    try:
        r=requests.get(url,timeout=10)
        return r.json()
    except:
        return {"price":"unavailable"}
