"""Conservative XCTest placeholder rejection; not semantic coverage proof or Swift compilation."""
import argparse,json,re,hashlib
from pathlib import Path


def mask_comments_and_strings(source, strings=False):
    # Retain offsets/line breaks for function discovery. Raw/multiline strings are masked.
    out=list(source);i=0;length=len(source)
    while i<length:
        start=i
        if source.startswith('//',i):
            end=source.find('\n',i);end=length if end<0 else end
        elif source.startswith('/*',i):
            depth=1;end=i+2
            while end<length and depth:
                if source.startswith('/*',end):depth+=1;end+=2
                elif source.startswith('*/',end):depth-=1;end+=2
                else:end+=1
            if depth:raise ValueError('Unclosed Swift comment')
        elif source[i]=='"' or source[i]=='#' and re.match(r'#+"',source[i:]):
            raw=re.match(r'#*',source[i:]).group();quote=i+len(raw)
            token='"""' if source.startswith('"""',quote) else '"';closing=token+raw;end=quote+len(token)
            while end<length:
                if not raw and source[end]=='\\':end+=2;continue
                if source.startswith(closing,end):end+=len(closing);break
                end+=1
            else:raise ValueError('Unclosed Swift string')
            if not strings:i=end;continue
        else:i+=1;continue
        for n in range(start,end):
            if out[n]!='\n':out[n]=' '
        i=end
    return ''.join(out)


def methods(source):
    syntax=mask_comments_and_strings(source,True);result={}
    for match in re.finditer(r'\bfunc\s+(test\w*)\s*\([^)]*\)[^{]*\{',syntax):
        end=match.end();depth=1
        while end<len(syntax) and depth:
            depth+=(syntax[end]=='{')-(syntax[end]=='}');end+=1
        if depth:raise ValueError('Unbalanced test body')
        name=match[1]
        if name in result:raise ValueError('Duplicate test method name needs unambiguous class-scoped inspection: '+name)
        result[name]=source[match.end():end-1]
    return result


def inspect(source,kind,expected=()):
    if kind not in ('unit-tests','ui-tests'):raise ValueError('Unknown test kind')
    if '&#' in source:raise ValueError('HTML-encoded text is not Swift source')
    found=methods(source);errors=[]
    if not found:errors.append('No executable XCTest test methods')
    for identifier in expected:
        name=identifier.split('/')[-1].removesuffix('()')
        if name not in found:errors.append('Manifest test method missing: '+identifier)
    signatures={}
    for name,body in found.items():
        signature=body_signature(body)
        if signature in signatures:errors.append(name+': duplicate executable test body of '+signatures[signature]+'; different names do not establish different scenarios')
        else:signatures[signature]=name
        code=mask_comments_and_strings(body,True)
        if re.search(r'\b(?:XCTSkip|XCTSkipIf|XCTSkipUnless)\s*\(',code):errors.append(name+': skipped tests cannot satisfy acceptance')
        if re.search(r'\b(?:TODO|FIXME|placeholder)\b',code,re.I):errors.append(name+': unresolved placeholder')
        if re.search(r'\bXCTAssert\s*\(\s*true\s*[,)]',code) or re.search(r'\bXCTAssertNil\s*\(\s*nil\s*[,)]',code):errors.append(name+': unconditional passing assertion')
        assertions=re.findall(r'\bXCTAssert\w*\s*\(',code)
        if not assertions:errors.append(name+': no direct XCTest assertion; helper-only tests need explicit source review and a direct outcome oracle')
        if re.search(r'\bXCTAssert(?:True\s*\(\s*true|False\s*\(\s*false)\s*[,)]',code):errors.append(name+': unconditional passing assertion')
        for m in re.finditer(r'\bXCTAssert(?:Equal|NotEqual|GreaterThan|LessThan)\s*\(\s*([^,\n]+)\s*,\s*([^,\n)]+)',code):
            left,right=m[1].strip(),m[2].strip()
            if left==right or re.fullmatch(r'(?:true|false|nil|[\d.]+)',left) and re.fullmatch(r'(?:true|false|nil|[\d.]+)',right):errors.append(name+': self/constant comparison is not an outcome oracle')
        # A constant alias is equally vacuous; this deliberately covers simple forms only.
        aliases=re.findall(r'\b(?:let|var)\s+(\w+)\s*=\s*(true|false)\b',code)
        for alias,value in aliases:
            if re.search(r'XCTAssert'+('True' if value=='true' else 'False')+r'\s*\(\s*'+re.escape(alias)+r'\s*[,)]',code):errors.append(name+': assertion only checks a local constant')
    syntax=mask_comments_and_strings(source,True)
    if kind=='ui-tests':
        if not re.search(r'\bXCUIApplication\s*\(',syntax):errors.append('UI tests never create XCUIApplication')
        if not re.search(r'\.launch\s*\(',syntax):errors.append('UI tests never launch the app')
    return {'status':'blocked' if errors else 'static-source-check-passed','kind':kind,'methodsChecked':len(found),'errors':sorted(set(errors)),'limitation':'Conservative source rejection only; independent scenario/SUT/oracle review, executed xcresult and native visual comparison remain required'}


def body_signature(body):
    # Keep literal values and identifiers; remove comments and insignificant whitespace only.
    clean=mask_comments_and_strings(body)
    tokens=re.findall(r'#+".*?"#+|"(?:\\.|[^"\\])*"|\w+|[^\s]',clean,re.S)
    return hashlib.sha256(json.dumps(tokens,ensure_ascii=False).encode()).hexdigest()


def validate_manifest(repository,manifest):
    root=Path(repository).resolve()
    signatures={}
    for entry in manifest['entries']:
        path=(root/entry['path']).resolve()
        if not path.is_relative_to(root) or not path.is_file() or path.suffix!='.swift':raise ValueError('Native Swift XCTest source required')
        if hashlib.sha256(path.read_bytes()).hexdigest()!=entry['sha256']:raise ValueError('Stale XCTest source hash')
        report=inspect(path.read_text(),manifest['kind'],entry.get('testIds',[]))
        if report['status']=='blocked':raise ValueError('Test source quality failed: '+entry['path']+'; '+'; '.join(report['errors']))
        for name,body in methods(path.read_text()).items():
            signature=body_signature(body)
            if signature in signatures:raise ValueError('Duplicate test bodies across manifest sources: '+signatures[signature]+' and '+entry['path']+'/'+name)
            signatures[signature]=entry['path']+'/'+name
    return True


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',required=True);p.add_argument('--kind',required=True,choices=['unit-tests','ui-tests']);p.add_argument('--out',required=True);a=p.parse_args()
    report=inspect(Path(a.source).read_text(),a.kind);Path(a.out).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));return 2 if report['status']=='blocked' else 0
if __name__=='__main__':raise SystemExit(main())
