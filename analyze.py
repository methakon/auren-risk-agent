
import requests
import json
import sys

def analyze_portfolio(weights, period="1y"):
    url = "https://auren-api-8yrq.onrender.com/risk"
    payload = {
        "weights": weights,
        "period": period
    }
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error: {e}")
        return None

def print_report(data):
    if not data:
        return
    
    print("="*40)
    print(f"AUREN RISK REPORT - {data['level'].upper()} RISK")
    print(f"Risk Score: {data['score']}/100")
    print("="*40)
    
    print("\nReasons:")
    for reason in data['reasons']:
        print(f"- {reason}")
    
    print("\nSector Exposure:")
    for sector, weight in data['sector_exposure'].items():
        print(f"- {sector}: {weight*100:.1f}%")
        
    print("\nStress Scenarios:")
    for scenario, impact in data['stress'].items():
        print(f"- {scenario}: {impact*100:+.2f}%")
        
    print("\n" + "="*40)
    print(data['disclaimer'])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            weights = json.loads(sys.argv[1])
        except:
            print("Usage: python demo.py '{\"AAPL\": 50, \"TSLA\": 50}'")
            sys.exit(1)
    else:
        weights = {"AAPL": 100}
        
    print(f"Analyzing portfolio: {weights}")
    report = analyze_portfolio(weights)
    print_report(report)
