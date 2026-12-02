"""Conservative Dart test-source checks; not a Dart compiler or semantic proof."""
import ast
import hashlib
import json
import re
from pathlib import Path
from validate_artifacts import validate_schema


def tokens(source):
    """Keep literals, drop comments, and reject unterminated lexical constructs."""
    result=[]; i=0
    while i<len(source):
        if source[i].isspace(): i+=1; continue
        if source.startswith('//',i):
            end=source.find('\n',i); i=len(source) if end<0 else end; continue
        if source.startswith('/*',i):
            depth=1;i+=2
            while i<len(source) and depth:
                if source.startswith('/*',i):depth+=1;i+=2
                elif source.startswith('*/',i):depth-=1;i+=2
                else:i+=1
            if depth:raise ValueError('Unclosed Dart comment')
            continue
        raw=source[i:i+1] in ('r','R') and source[i+1:i+2] in ('"',"'")
        start=i
        if raw:i+=1
        if source[i:i+1] in ('"',"'"):
            quote=source[i]*3 if source.startswith(source[i]*3,i) else source[i]
            i+=len(quote)
            while i<len(source):
                if not raw and source[i]=='\\':i+=2;continue
                if source.startswith(quote,i):i+=len(quote);break
                i+=1
            else:raise ValueError('Unclosed Dart string')
            result.append(source[start:i]);continue
        match=re.match(r'[A-Za-z_$][\w$]*|\d+(?:\.\d+)?|=>|==|!=|&&|\|\||\?\?',source[i:])
        if match:result.append(match[0]);i+=len(match[0])
        else:result.append(source[i]);i+=1
    return result


def _matching(items):
    stack=[]; pairs={}; opening={'(':')','[':']','{':'}'}
    for i,t in enumerate(items):
        if t in opening:stack.append(i)
        elif t in (')',']','}'):
            if not stack or opening[items[stack[-1]]]!=t:raise ValueError('Unbalanced Dart delimiters')
            left=stack.pop();pairs[left]=i
    if stack:raise ValueError('Unbalanced Dart delimiters')
    return pairs


def _literal_name(token):
    raw=token[:1].lower()=='r' and token[1:2] in ('"',"'")
    if not raw and '$' in token:raise ValueError('Interpolated test names require explicit unsupported-syntax review')
    try:value=ast.literal_eval(token)
    except (ValueError,SyntaxError):raise ValueError('Static literal Dart test/group name required')
    if not isinstance(value,str) or not value.strip():raise ValueError('Nonempty literal test/group name required')
    return value


def _signature(items):
    return hashlib.sha256(json.dumps(items,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()


def declarations(source):
    items=tokens(source);pairs=_matching(items);found={}
    def visit(start,end,prefix=()):
        i=start
        while i<end:
            kind=items[i]
            if kind not in ('test','testWidgets','group') or i and items[i-1]=='.' or items[i+1:i+2]!=['(']:i+=1;continue
            close=pairs[i+1]
            if i+3>=close or items[i+3]!=',':raise ValueError('Literal test/group name and direct callback required')
            name=_literal_name(items[i+2]);callback=i+4
            if items[callback:callback+1]!=['(']:raise ValueError('Direct test/group callback required')
            body=pairs[callback]+1
            if items[body:body+1]==['async']:body+=1
            if items[body:body+1]!=['{']:raise ValueError('Block callback required; arrow/helper callbacks need review')
            finish=pairs[body]
            if finish>=close:raise ValueError('Malformed test callback')
            for arg in _arguments(items,i+1,pairs)[2:]:
                if arg[:2]==['skip',':'] and arg!=['skip',':','false']:
                    raise ValueError('Skipped/computed-skip test or group cannot satisfy acceptance')
            full=' '.join((*prefix,name))
            if kind=='group':visit(body+1,finish,(*prefix,name))
            else:
                if full in found:raise ValueError('Duplicate full Dart test name: '+full)
                found[full]={'kind':kind,'body':items[body+1:finish],'bodySha256':_signature(items[body+1:finish])}
            i=close+1
    visit(0,len(items))
    return found


def _arguments(items, opening, pairs):
    result=[];begin=opening+1;i=begin;end=pairs[opening]
    while i<end:
        if items[i] in ('(','[','{'):i=pairs[i]+1;continue
        if items[i]==',':result.append(items[begin:i]);begin=i+1
        i+=1
    if begin<end:result.append(items[begin:end])
    return result


def inspect(source,kind):
    if kind not in ('unit-tests','ui-tests'):raise ValueError('Explicit Flutter unit-tests/ui-tests kind required')
    cases=declarations(source);errors=[];signatures={}
    if not cases:errors.append('No direct executable Dart tests')
    for name,case in cases.items():
        body=case['body'];pairs=_matching(body)
        if kind=='unit-tests' and case['kind']!='test':errors.append(name+': widget tests cannot substitute for unit tests')
        if kind=='ui-tests' and case['kind']!='testWidgets':errors.append(name+': UI layer requires testWidgets source')
        sig=case['bodySha256']
        if sig in signatures:errors.append(name+': duplicate executable test body of '+signatures[sig])
        signatures[sig]=name
        if 'UnimplementedError' in body:errors.append(name+': unimplemented test body')
        assertions=[];aliases={}
        for i,t in enumerate(body):
            if t in ('final','const') and i+3<len(body) and body[i+2]=='=' and body[i+4:i+5]==[';']:
                aliases[body[i+1]]=body[i+3]
            if t in ('expect','expectLater') and (not i or body[i-1]!='.') and body[i+1:i+2]==['(']:
                args=_arguments(body,i+1,pairs);assertions.append(args)
        if not assertions:errors.append(name+': direct observable expect/expectLater required')
        for args in assertions:
            if len(args)<2:errors.append(name+': incomplete expectation');continue
            actual,matcher=args[:2]
            if len(actual)==1:
                atom=aliases.get(actual[0],actual[0])
                if atom in ('true','false','null') or re.fullmatch(r'\d+(?:\.\d+)?',atom) or atom[:1] in ('"',"'"):
                    errors.append(name+': constant/constant-alias subject is not an outcome oracle')
            if matcher==actual or matcher in (['equals','(',*actual,')'],['same','(',*actual,')']):
                errors.append(name+': self-comparison cannot establish an outcome')
    return {'status':'blocked' if errors else 'static-source-check-passed','kind':kind,
            'tests':{name:{'kind':c['kind'],'bodySha256':c['bodySha256']} for name,c in cases.items()},
            'errors':sorted(set(errors)),'semanticOracleAcceptance':False,'executionVerified':False,'productionReady':False,
            'limitations':['Conservative direct literal/block-callback subset, not Dart compilation or semantic coverage',
                           'Independent production-subject/action/oracle review and executed current receipts remain required']}


def audit(repository,manifest_file):
    root=Path(repository).resolve();manifest_path=Path(manifest_file)
    manifest=json.loads(manifest_path.read_text());validate_schema('work-manifest',manifest)
    kind=manifest['kind']
    if kind not in ('unit-tests','ui-tests'):raise ValueError('Flutter test manifest kind required')
    paths=set();identifiers=set();bodies={};reports=[]
    for entry in manifest['entries']:
        relative=entry['path'];path=(root/relative).resolve()
        if (Path(relative).is_absolute() or relative!=Path(relative).as_posix() or '..' in Path(relative).parts or not path.is_relative_to(root)
                or not path.is_file() or not relative.endswith('_test.dart')
                or Path(relative).parts[0] not in ('test','integration_test') or relative in paths):
            raise ValueError('Unique contained Flutter test source required')
        paths.add(relative)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=entry['sha256']:raise ValueError('Stale Flutter test source hash')
        report=inspect(path.read_text(),kind)
        names={relative+'::'+name:name for name in report['tests']}
        if not entry['testIds'] or set(entry['testIds'])!=set(names):
            raise ValueError('Manifest must declare exact full file::test names, including group prefixes')
        if identifiers.intersection(names):raise ValueError('Reused Flutter test identity')
        identifiers.update(names)
        for name,c in report['tests'].items():
            sig=c['bodySha256'];full=relative+'::'+name
            if sig in bodies:report['errors'].append('Duplicate executable body across sources: '+full+' and '+bodies[sig])
            bodies[sig]=full
        if report['errors']:report['status']='blocked'
        reports.append({'path':relative,'sha256':entry['sha256'],**report})
    errors=[{'path':r['path'],'reason':e} for r in reports for e in r['errors']]
    return {'schemaVersion':'1.0','runtime':'flutter','status':'blocked' if errors else 'static-source-check-passed',
            'manifestSha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest(),'kind':kind,
            'testCount':len(identifiers),'files':reports,'gaps':errors,
            'semanticOracleAcceptance':False,'executionVerified':False,'productionReady':False}


def audit_execution(repository,manifest_files,receipt_file):
    """Re-read source gates and actual host results; never promote local receipts."""
    from flutter_behavior_audit import verify_receipt
    if not manifest_files or len(set(map(str,manifest_files)))!=len(manifest_files):
        raise ValueError('Unique explicit source manifests required')
    reports=[audit(repository,path) for path in manifest_files]
    kinds=[r['kind'] for r in reports]
    if len(set(kinds))!=len(kinds):raise ValueError('One complete manifest per test layer required')
    identifiers=set();bodies={}
    for report in reports:
        for entry in report['files']:
            for name,case in entry['tests'].items():
                identifier=entry['path']+'::'+name;sig=case['bodySha256']
                if identifier in identifiers or sig in bodies:
                    raise ValueError('Aliased test identity/body across source layers')
                identifiers.add(identifier);bodies[sig]=identifier
    tests,receipt=verify_receipt(repository,receipt_file)
    if identifiers!=tests:
        raise ValueError('Source manifests must exactly cover the executed host test identities')
    if identifiers!=set(receipt['expectedTestIds']):
        raise ValueError('Source manifests must exactly cover the planned expected host test identities')
    gaps=[g for r in reports for g in r['gaps']]
    return {'schemaVersion':'1.0','runtime':'flutter','scope':'current-source-and-host-evidence',
            'status':'blocked' if gaps else 'source-and-host-evidence-verified',
            'receiptSha256':hashlib.sha256(Path(receipt_file).read_bytes()).hexdigest(),
            'manifestHashes':{str(Path(p).resolve()):r['manifestSha256'] for p,r in zip(manifest_files,reports)},
            'testCount':len(tests),'layers':sorted(kinds),'sourceAudits':reports,'gaps':gaps,
            'hostCaseMappingsVerified':not gaps,'semanticOracleAcceptance':False,
            'nativeAcceptance':False,'lifecycleAcceptance':False,'productionReady':False,
            'limitations':['Current local source and host execution consistency only; not CI/provider attestation',
                           'Reported layers do not imply both unit/UI are present or all requirement criteria covered',
                           'Native, requirement mapping, effects, semantic/visual review and delivery gates remain required']}
