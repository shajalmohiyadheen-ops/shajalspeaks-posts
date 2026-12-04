# usage: python3 gen.py <spec.py>  -> writes reels/<k>/lines.json + cfg.py
import json,sys
sp={}; exec(open(sys.argv[1]).read(),sp)
k=sp['K']; U=sp['U']; H=sp['HOOK']; hook_n=sp['HOOK_N']; stk=sp.get('STK',[])
lines=[u[2] for u in U]
json.dump(lines,open(f'/home/claude/repo/kit/reels/{k}/lines.json','w'),ensure_ascii=False)
nst=max(u[0] for u in U)
out=["import json as _j","T = _j.load(open(K + '/times_c.json'))",f"NSTEPS = {nst}","LABEL_RGB = (255, 255, 255)","BODY_END = T[-1][1] + 0.6",
f"SLAM = T[{hook_n-1}][1] - 0.35","TICKS = None",
f"HOOK = dict(pill=None, a_text={H[0]!r}, size_a=70, a_col='W', b_label={H[1]!r}, b_static={H[2]!r}, b_start=T[{max(1,hook_n-1)}][0] + 0.1, b_col0='W', b_col1='Y', label_size=56, label_col='W', label_y=840, b_y=960, slam_text={H[3]!r}, size_s=96)",
"A = ('small', [('R', 'ANOOP')]); I = ('small', [('G', 'ISMAIL')])","LINES = ["]
prev=(None,None)
for i,u in enumerate(U):
    if i<hook_n: continue
    st,who,txt=u[0],u[1],u[2]; scr=u[3] if len(u)>3 and u[3] else txt
    col={'a':'W','i':'G','n':'W','y':'Y'}[who]
    style='big' if len(scr)<70 else 'small'
    blocks=[]
    if who in 'ai' and (prev[0]!=st or prev[1]!=who): blocks.append('A' if who=='a' else 'I')
    if st==nst and 'comment' in scr:
        kw=scr.split(' ')[0]; blocks.append(f"('big', [('Y', {kw+' '!r}), ('W', {scr[len(kw)+1:]!r})])")
    else: blocks.append(f"({style!r}, [({col!r}, {scr!r})])")
    out.append(f" (T[{i}], {st}, [{', '.join(blocks)}]),")
    prev=(st,who)
out.append("]")
out.append("_S = 'stickers/'")
out.append("def _end(i): return T[i][0] - 0.42")
out.append("STICKERS = ["+",".join(f"(_S + {s!r}, T[{a}][0] + 0.1, _end({b}), 780, None, 170)" for s,a,b in stk)+"]")
out.append("exec(open('reels/fu_v2/hook_fu.py').read())")
open(f'/home/claude/repo/kit/reels/{k}/cfg.py','w').write('\n'.join(out)+'\n')
print(k,'units',len(U),'steps',nst)
