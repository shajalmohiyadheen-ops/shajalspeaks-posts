import json as _j
T = _j.load(open(K + '/times_c.json'))
NSTEPS = 7
LABEL_RGB = (255, 255, 255)
BODY_END = T[-1][1] + 0.6
SLAM = T[1][1] - 0.35
TICKS = None
HOOK = dict(pill=None, a_text='EMAIL: 400 WORDS', size_a=70, a_col='W', b_label='EVERYTHING', b_static='INCLUDED', b_start=T[1][0] + 0.1, b_col0='W', b_col1='Y', label_size=56, label_col='W', label_y=840, b_y=960, slam_text='REPLY: 0', size_s=96)
A = ('small', [('R', 'ANOOP')]); I = ('small', [('G', 'ISMAIL')])
LINES = [
 (T[2], 1, [('big', [('W', 'ദമ്മാമിലെ ഒരു logistics company.')])]),
 (T[3], 1, [('big', [('W', '300 drivers.')])]),
 (T[4], 1, [('big', [('W', 'Operations head-ന് ഒരു email.')])]),
 (T[5], 2, [A, ('big', [('W', 'Company history, 1998 മുതൽ.')])]),
 (T[6], 2, [('big', [('W', '14 products. ISO certificate.')])]),
 (T[7], 2, [('big', [('W', 'Subject: "Introduction."')])]),
 (T[8], 2, [('big', [('W', 'അന്ന് ആ inbox-ൽ 212 emails.')])]),
 (T[9], 2, [('big', [('W', 'ഇത് 213-ാമത്.')])]),
 (T[10], 3, [I, ('big', [('G', 'അതേ ആൾക്ക് 3 lines.')])]),
 (T[11], 3, [('big', [('G', 'Subject: "Driver overtime"')])]),
 (T[12], 4, [I, ('big', [('G', '"Sir, drivers-ന്റെ overtime-ൽ തർക്കം ഉണ്ടോ?')])]),
 (T[13], 4, [('big', [('G', 'ദമ്മാമിലെ ഒരു warehouse-ൽ ഒരു മാസം കൊണ്ട് തീർത്തു.')])]),
 (T[14], 4, [('big', [('G', '15 മിനിറ്റ് call: Tuesday-ഓ Wednesday-ഓ?"')])]),
 (T[15], 5, [I, ('big', [('G', 'Reply: "Wednesday, 10 മണി."')])]),
 (T[16], 6, [('big', [('Y', 'Line 1: അവരുടെ problem.')])]),
 (T[17], 6, [('big', [('Y', 'Line 2: മറ്റൊരാൾക്ക് കിട്ടിയ result.')])]),
 (T[18], 6, [('big', [('Y', 'Line 3: രണ്ട് option ഉള്ള ചോദ്യം.')])]),
 (T[19], 6, [('big', [('W', '"Meeting വേണോ?" എന്നല്ല.')])]),
 (T[20], 6, [('big', [('Y', '"Tuesday-ഓ Wednesday-ഓ?"')])]),
 (T[21], 7, [('big', [('W', '3-line templates വേണോ?')])]),
 (T[22], 7, [('big', [('Y', 'MESSAGE '), ('W', 'എന്ന് comment ചെയ്യൂ.')])]),
]
_S = 'stickers/'
def _end(i): return T[i][0] - 0.42
STICKERS = [(_S + 'chat.png', T[7][0] + 0.1, _end(10), 780, None, 170)]
exec(open('reels/fu_v2/hook_fu.py').read())
