class MPCClient:
    def __init__(self, config):
        self.config = config
        self.base_url = config['base_url']
        self.api_key = config['api_key']

    def execute_action(self, action, data):
        import requests
        
        url = f"{self.base_url}/{action}"
        headers = {
            'Authorization': f"Bearer {self.api_key}",
            'Content-Type': 'application/json'
        }
        
        response = requests.post(url, json=data, headers=headers)
        
        if response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()