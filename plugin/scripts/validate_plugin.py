#!/usr/bin/env python3
"""Validate documented host structure, YAML frontmatter and local schemas."""
import json
import re
import sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]

def validate(root=ROOT):
    errors=[]
    def read(name):
        try:return json.loads((root/name).read_text())
        except (ValueError,OSError) as e:errors.append(f'{name}: {e}');return {}
    manifest=read('plugin.json')
    if set(manifest)-{'$schema','name','description'}:errors.append('Unsupported manifest fields')
    if not isinstance(manifest.get('name'),str) or not re.fullmatch(r'[A-Za-z0-9_-]+',manifest['name']):errors.append('Invalid manifest name')
    if not isinstance(manifest.get('description'),str) or not manifest['description'].strip():errors.append('Missing manifest description')
    if manifest.get('$schema')!='https://antigravity.google/schemas/v1/plugin.json':errors.append('Unexpected manifest schema URL')
    config=read('mcp_config.json')
    for name,cfg in config.get('mcpServers',{}).items():
        if bool(cfg.get('command'))==bool(cfg.get('serverUrl')):errors.append(f'{name}: choose exactly one transport')
        if 'url' in cfg or 'httpUrl' in cfg:errors.append(f'{name}: legacy URL field')
        if cfg.get('headers') or cfg.get('oauth'):errors.append(f'{name}: credentials/config belong in host, not public bundle')
    skills=list(root.glob('skills/*/SKILL.md'));agents=list(root.glob('agents/*.md'))
    if not skills or not agents:errors.append('Missing skill or agent definitions')
    names=set()
    documented_tools={'view_file','list_dir','grep_search','write_to_file','replace_file_content','multi_replace_file_content','run_command'}
    for path in skills+agents:
        try:
            text=path.read_text()
            if not text.startswith('---\n'):raise ValueError('Missing YAML frontmatter')
            chunks=text.split('---',2)
            if len(chunks)!=3 or not chunks[2].strip():raise ValueError('Missing executable procedure body')
            meta=yaml.safe_load(chunks[1])
            if not isinstance(meta,dict):raise ValueError('Frontmatter must be an object')
            for key in ('name','description'):
                if not isinstance(meta.get(key),str) or not meta[key].strip():raise ValueError('Missing '+key)
            if meta['name'] in names:raise ValueError('Duplicate customization name')
            names.add(meta['name'])
            if path in skills and meta['name']!=path.parent.name:raise ValueError('Skill folder/name mismatch')
            if path in agents:
                if meta.get('subagent') is not True:raise ValueError('Agent must be invocable')
                if set(meta.get('tools',[]))-documented_tools:raise ValueError('Unknown local tools in agent')
        except (ValueError,OSError,yaml.YAMLError) as e:errors.append(f'{path.relative_to(root)}: {e}')
    hooks=read('hooks.json')
    if hooks:errors.append('No unchecked shell hooks are permitted in this release candidate')
    for path in (root/'schemas').glob('*.json'):
        try:Draft202012Validator.check_schema(json.loads(path.read_text()))
        except Exception as e:errors.append(f'{path.name}: {e}')
    return errors

def main():
    errors=validate()
    print('PASS: plugin structure, agent/skill frontmatter and schemas' if not errors else '\n'.join('ERROR: '+e for e in errors))
    return bool(errors)
if __name__=='__main__':sys.exit(main())
