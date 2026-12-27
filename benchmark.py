import argparse, json, pathlib, subprocess, datetime
CATEGORIES=['project_scope','code_quality','architecture','development_process','implementation','ai_agents','automation','integrations','data_management','testing','security','reliability','performance','ui_ux','documentation','scalability','deployment','economics','technical_debt','production_readiness']
CRITERIA=['scope','functionality','quality','verification','robustness']
EXT={'.py','.js','.jsx','.ts','.tsx','.java','.kt','.go','.rs','.c','.cpp','.h','.hpp','.cs','.rb','.php','.swift','.vue','.svelte','.sql','.sh','.ps1','.dart','.scala','.r','.lua','.html','.css'}
EXCLUDED={'vendor','node_modules','dist','build','coverage','__pycache__','.venv','venv','generated','backup','backups','third_party'}
def size_class(n):
 return 'S'+str(1+sum(n>=x for x in [1000,10000,50000,150000,500000,1000000,5000000]))
def scan(root):
 root=pathlib.Path(root).resolve()
 def git(*args): return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.DEVNULL)
 paths=[pathlib.Path(x) for x in git('ls-files','-z').decode('utf-8',errors='surrogateescape').split('\0') if x]
 files=[]; langs={}; total=0; tests=0; docs=0; excluded=0; unreadable=[]
 for p in paths:
  f=root/p
  if any(x.lower() in EXCLUDED for x in p.parts) or '.min.' in p.name or p.name.endswith('.generated.py') or f.is_symlink() or not f.is_file(): excluded+=1; continue
  files.append(p)
  if p.suffix.lower() in {'.md','.rst','.adoc'}: docs+=1
  if p.suffix.lower() not in EXT: continue
  if any(x.lower() in {'test','tests','__tests__','spec'} for x in p.parts) or p.stem.startswith('test_') or '.test.' in p.name or '.spec.' in p.name: tests+=1; continue
  try: lines=f.read_text(encoding='utf-8').splitlines()
  except (UnicodeError,OSError): unreadable.append(str(p)); continue
  n=sum(bool(x.strip()) for x in lines); total+=n; langs[p.suffix.lower()]=langs.get(p.suffix.lower(),0)+n
 return {'benchmark_version':'PBS-1.0','evaluation_date':datetime.datetime.now(datetime.timezone.utc).isoformat(),'project_name':root.name,'commit':git('rev-parse','HEAD').decode().strip(),'working_tree_dirty':bool(git('status','--porcelain')),'tracked_files':len(paths),'included_files':len(files),'excluded_files':excluded,'nonblank_source_lines_proxy':total,'source_lines_of_code':None,'project_size_class':None,'source_files_read':sum(1 for p in files if p.suffix.lower() in EXT)-tests-len(unreadable),'test_files':tests,'documentation_files':docs,'nonblank_lines_by_extension':langs,'unreadable_source_files':unreadable,'limitations':['Nonblank line counts include comments; verified own-code SLOC and size class require a language-aware audit.','Tracked working-tree files only; generated and third-party code exclusions are heuristic.']}
def score(evidence):
 result={}; known=applicable=0; eligible=[]
 for cat in CATEGORIES:
  supplied=evidence.get(cat,{})
  vals=[]; count=0
  for k in CRITERIA:
   v=supplied.get(k,'N/D')
   if v=='N/A': continue
   count+=1
   if v=='N/D': continue
   if type(v) is not int or v not in (0,5,10,15,20): raise ValueError(f'Invalid score: {cat}.{k}')
   vals.append(v)
  known+=len(vals); applicable+=count
  coverage=len(vals)/count if count else None
  s=sum(vals)/len(vals)*5 if vals else None
  status='not_applicable' if not count else 'insufficient' if coverage<.6 else 'final' if coverage==1 else 'provisional'
  if status in ('final','provisional'): eligible.append(s)
  result[cat]={'score':s if status in ('final','provisional') else None,'evidence_coverage_percentage':round(coverage*100,1) if coverage is not None else None,'status':status}
 cov=known/applicable*100 if applicable else None
 return {'category_scores':result,'overall_score':round(sum(eligible)/len(eligible),1) if eligible else None,'raw_points':round(sum(eligible),1),'possible_points':100*len(eligible),'evidence_coverage_percentage':round(cov,1) if cov is not None else None,'score_status':'insufficient' if not eligible else 'provisional' if cov<80 or any(v['status'] in ('provisional','insufficient') for v in result.values()) else 'final'}
def compare(paths):
 reports=[json.loads(pathlib.Path(p).read_text()) for p in paths]
 if any(r.get('benchmark_version')!='PBS-1.0' for r in reports): raise ValueError('Benchmark version mismatch')
 rows=['| Metric | '+' | '.join(str(r.get('project_name','Unknown')).replace('|',' ') for r in reports)+' |','|---|'+'---:|'*len(reports)]
 for key in ['source_lines_of_code','project_size_class','overall_score','evidence_coverage_percentage','score_status']+CATEGORIES:
  values=[r.get('category_scores',{}).get(key,{}).get('score') if key in CATEGORIES else r.get(key) for r in reports]
  rows.append('| '+key+' | '+' | '.join('N/D' if v is None else str(v) for v in values)+' |')
 return '\n'.join(rows)+'\n'
def main():
 p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
 s=sub.add_parser('scan'); s.add_argument('root'); s.add_argument('--evidence'); s.add_argument('--output',default='pbs-report.json')
 c=sub.add_parser('compare'); c.add_argument('reports',nargs='+')
 a=p.parse_args()
 if a.cmd=='compare': print(compare(a.reports)); return
 r=scan(a.root); r.update(score(json.loads(pathlib.Path(a.evidence).read_text()) if a.evidence else {})); pathlib.Path(a.output).write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8'); print(compare([a.output]))
if __name__=='__main__': main()
