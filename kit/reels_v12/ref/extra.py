# REFER extras (Shajal, 28 Nov): applause at "ribbon cut" in the hook, coffee pour at "Arabic coffee". Run after emo.py.
import json, sys; sys.path.insert(0,'.')
import sfx_extra as S
k='reels/ref'; T=json.load(open(k+'/times_c.json'))
a0=T[0][0]+1.15; a1=T[1][1]+0.25
ap=S.applause(a1-a0); S.add(k,ap,a0,0.26)
po=S.pour(1.45); S.add(k,po,T[8][0]-0.05,0.24)
ck=S.click(); S.add(k,ck,T[20][0]+0.15,0.34); S.wr('/home/claude/out/like-click-sample.wav',ck*0.7)
S.wr('/home/claude/out/applause-sample.wav',ap*0.7); S.wr('/home/claude/out/coffee-pour-sample.wav',po*0.7)
print('click at',round(T[20][0]+0.15,2)); print('applause',round(a0,2),'->',round(a1,2),'| pour at',round(T[8][0]-0.05,2))
