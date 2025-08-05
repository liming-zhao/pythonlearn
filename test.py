import json
with open('data.json') as f:
    data = json.load(f)
    value = data['name']
    print(f'value={value}')
    value = data['address']['city']
    print(f'value={value}')
    value = data['cars'][0]
    print(f'value={value}')
