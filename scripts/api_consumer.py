"""Consume REST APIs and display formatted results."""
import requests
import json
import argparse

def fetch_api(url, method='GET', headers=None, data=None):
    response = requests.request(method, url, headers=headers or {}, json=data)
    return response.status_code, response.json()

def pretty_print(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('--method', default='GET')
    parser.add_argument('--header', action='append', default=[])
    parser.add_argument('--data', help='JSON body')
    args = parser.parse_args()
    
    headers = {}
    for h in args.header:
        key, val = h.split(':', 1)
        headers[key.strip()] = val.strip()
    
    data = json.loads(args.data) if args.data else None
    status, body = fetch_api(args.url, args.method, headers, data)
    print(f"Status: {status}")
    pretty_print(body)
