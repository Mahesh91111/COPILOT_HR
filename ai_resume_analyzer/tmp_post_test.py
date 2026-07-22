from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
data = {'title': 'Mahesh', 'description': 'it is Generative Ai', 'company': 'Ignitiz Solutions', 'experience': 'Experienced', 'skills': 'GenAI', 'required_skills': 'GenAi'}
resp = client.post('/jobs/', json=data)
print('status', resp.status_code)
print(resp.text)
if 'application/json' in resp.headers.get('content-type', ''):
    print(resp.json())
else:
    print('non-json response')
