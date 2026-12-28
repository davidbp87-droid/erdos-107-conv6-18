import copy, itertools, json, subprocess, sys, os, tempfile, shutil
# Corrupt copies in temp dirs; verify.py must fail on each
def run(mutate, name):
    d=tempfile.mkdtemp()
    for f in ['verify.py','witness18.json','signotope18.json']: shutil.copy(f,d)
    mutate(d)
    r=subprocess.run([sys.executable,'verify.py'],cwd=d,capture_output=True,text=True)
    print(name,'exit',r.returncode,'rejected' if r.returncode!=0 else 'NOT REJECTED')
    assert r.returncode!=0
def m_dup(d):
    w=json.load(open(d+'/witness18.json')); w['points'][17]=w['points'][16]; json.dump(w,open(d+'/witness18.json','w'))
def m_move(d):
    w=json.load(open(d+'/witness18.json')); w['points'][17]=[0,0]; json.dump(w,open(d+'/witness18.json','w'))
def m_flip(d):
    s=json.load(open(d+'/signotope18.json')); s['signs'][0]*=-1; json.dump(s,open(d+'/signotope18.json','w'))
def m_coll(d):
    w=json.load(open(d+'/witness18.json'))
    a,b=w['points'][0],w['points'][1]; w['points'][17]=[(a[0]+b[0])//2,(a[1]+b[1])//2]
    json.dump(w,open(d+'/witness18.json','w'))
run(m_dup,'duplicate_point'); run(m_move,'moved_point'); run(m_flip,'flipped_signotope_sign'); run(m_coll,'collinear_midpoint')
print('NEGATIVE CONTROLS OK')
