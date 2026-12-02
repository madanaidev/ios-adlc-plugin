"""Bind tool-executed capture events to the active workflow attempt, not host claims."""
import json
import uuid
from fidelity_contract import file_hash


def record(store, evidence, actual):
    phase=store.phase('implementation')
    if phase['status']!='running' or not phase['nonce']:
        raise ValueError('Native capture requires an active implementation attempt')
    if evidence['actualSha256']!=file_hash(actual):raise ValueError('Capture bytes changed')
    row=dict(evidence,captureId=uuid.uuid4().hex,attemptNonce=phase['nonce'])
    with store.transaction():
        store.db.execute('CREATE TABLE IF NOT EXISTS native_captures (id TEXT PRIMARY KEY, receipt TEXT NOT NULL)')
        store.db.execute('INSERT INTO native_captures VALUES (?,?)',(row['captureId'],json.dumps(row,sort_keys=True)))
        store.event('native-capture-recorded',{'captureId':row['captureId'],'screenId':row['screenId'],'actualSha256':row['actualSha256']})
    return row


def validate(store,evidence,screen,theme,language):
    table=store.db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='native_captures'").fetchone()
    row=store.db.execute('SELECT receipt FROM native_captures WHERE id=?',(evidence.get('captureId',''),)).fetchone() if table else None
    if not row or json.loads(row[0])!=evidence:
        raise ValueError('Capture is not a registered native tool execution; recapture with capture_simulator.py')
    if (evidence.get('screenId'),evidence.get('theme'),evidence.get('locale'))!=(screen,theme,language):
        raise ValueError('Registered capture screen/theme/locale mismatch')
    current=store.phase('implementation')
    if current['status']=='running' and current['nonce']!=evidence['attemptNonce']:
        raise ValueError('Capture belongs to a stale implementation attempt')
    from quality_policy import evidence_file
    for name in ('captureLog','identityLog'):
        evidence_file(store,evidence[name])
    return True
