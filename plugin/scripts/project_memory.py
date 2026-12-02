"""Durable decisions and bounded handoff memory; no credentials or inferred approvals."""
import json
import re
from pathlib import Path

SECRET_KEYS=re.compile(r'(password|secret|credential|access.?token|refresh.?token|api.?key|private.?key)',re.I)

def check_safe(value):
    if isinstance(value,dict):
        for key,item in value.items():
            if SECRET_KEYS.search(str(key)):raise ValueError('Credential fields must stay in host secret storage')
            check_safe(item)
    elif isinstance(value,list):
        for item in value:check_safe(item)
    elif isinstance(value,str):
        if re.search(r'-----BEGIN .*PRIVATE KEY|(?:ghp_|github_pat_)[A-Za-z0-9_]+',value):raise ValueError('Credential value must stay in host secret storage')

def initialize(store):
    store.db.execute('''CREATE TABLE IF NOT EXISTS decisions(
        decision_key TEXT PRIMARY KEY, revision INTEGER NOT NULL,
        value TEXT NOT NULL, source TEXT NOT NULL, status TEXT NOT NULL)''')

def record(store, decision):
    """Host records a sourced product fact; recording is never approval."""
    store.initialized();initialize(store);check_safe(decision)
    key=decision.get('key');source=decision.get('source');status=decision.get('status')
    if not isinstance(key,str) or not re.fullmatch(r'[a-z][a-z0-9.-]{1,80}',key):raise ValueError('Invalid decision key')
    if not isinstance(source,str) or not source.strip():raise ValueError('Decision requires source evidence')
    if status not in ('user-decided','observed','proposed','unresolved'):raise ValueError('Invalid decision status')
    if 'value' not in decision:raise ValueError('Decision value is required')
    value=json.dumps(decision['value'],sort_keys=True)
    with store.transaction():
        old=store.db.execute('SELECT * FROM decisions WHERE decision_key=?',(key,)).fetchone()
        if old and old['value']==value and old['source']==source and old['status']==status:return snapshot(store)
        revision=old['revision']+1 if old else 1
        store.db.execute('INSERT OR REPLACE INTO decisions VALUES (?,?,?,?,?)',(key,revision,value,source,status))
        store.event('decision-recorded',{'key':key,'revision':revision,'value':decision['value'],'source':source,'status':status})
    return snapshot(store)

def snapshot(store):
    store.initialized();initialize(store)
    return {'runId':store.snapshot()['runId'],'decisions':{r['decision_key']:{'value':json.loads(r['value']),'source':r['source'],'status':r['status'],'revision':r['revision']} for r in store.db.execute('SELECT * FROM decisions ORDER BY decision_key')},'approvalAuthority':'user-only','credentials':'host-only'}
