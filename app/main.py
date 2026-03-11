import json
import uuid
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI(title='DSAR Automation Engine', version='1.0.0')
DB = {}
MOCK_DATA = json.loads(Path('data/mock_records.json').read_text())

class DSARRequest(BaseModel):
    requester_name: str
    requester_email: EmailStr
    request_type: str = 'access'

@app.get('/')
def root():
    return {'message': 'DSAR Automation Engine is running.'}

@app.post('/requests')
def create_request(payload: DSARRequest):
    request_id = str(uuid.uuid4())
    DB[request_id] = {
        'id': request_id,
        'status': 'intake_complete',
        'payload': payload.model_dump(),
        'identity_verified': False,
        'records': [],
    }
    return DB[request_id]

@app.post('/requests/{request_id}/verify')
def verify_request(request_id: str):
    case = DB.get(request_id)
    if not case:
        raise HTTPException(status_code=404, detail='Request not found')
    email = case['payload']['requester_email']
    case['identity_verified'] = email.endswith('@example.com')
    case['status'] = 'identity_verified' if case['identity_verified'] else 'verification_failed'
    return case

@app.post('/requests/{request_id}/collect')
def collect_records(request_id: str):
    case = DB.get(request_id)
    if not case:
        raise HTTPException(status_code=404, detail='Request not found')
    if not case['identity_verified']:
        raise HTTPException(status_code=400, detail='Identity must be verified first')
    email = case['payload']['requester_email']
    matches = [r for r in MOCK_DATA if r.get('email') == email]
    case['records'] = matches
    case['status'] = 'response_ready'
    case['response_package'] = {
        'request_id': request_id,
        'request_type': case['payload']['request_type'],
        'matched_systems': [m['system'] for m in matches],
        'record_count': len(matches),
        'records': matches,
    }
    return case['response_package']

@app.get('/requests/{request_id}')
def get_request(request_id: str):
    case = DB.get(request_id)
    if not case:
        raise HTTPException(status_code=404, detail='Request not found')
    return case
