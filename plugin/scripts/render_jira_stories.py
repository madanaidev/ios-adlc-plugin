#!/usr/bin/env python3
"""Preview full Jira story descriptions locally before user approval."""
import argparse
from pathlib import Path
from run_store import RunStore
from adlc import atomic
from quality_policy import stories
from screen_contract import render_story
from validate_artifacts import load

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',required=True);a=p.parse_args();s=RunStore(a.run)
    try:
        stories(s,draft=True);details=load(s.safe_path('jira-story-details.json'));specs=load(s.safe_path('screen-specifications.json'))
        for pid,d in details.items():
            # Require filenames derived from known plan IDs, never free-form provider input.
            if not pid.startswith('PLAN-') or not pid[5:].isdigit():raise ValueError('Invalid plan ID')
            atomic(s.safe_path('jira-preview/'+pid+'.md'),render_story(d,specs))
        print('Rendered '+str(len(details))+' detailed Jira story previews in jira-preview/')
    except (ValueError,OSError,KeyError,TypeError) as e:p.exit(1,str(e)+'\n')
    finally:s.close()
if __name__=='__main__':main()
