import json as _j
T = _j.load(open(K + '/times_c.json'))
NSTEPS = 6
LABEL_RGB = (255, 255, 255)
BODY_END = T[-1][1] + 0.6
SLAM = T[3][1] - 0.45
TICKS = None
HOOK = dict(pill=None, a_text='9 MESSAGES: NO REPLY', size_a=70, a_col='W',
            b_label='10TH MESSAGE', b_static='REPLY IN 10 MIN', b_start=T[2][0] + 0.2,
            b_col0='W', b_col1='Y', label_size=56, label_col='W', label_y=840, b_y=960,
            slam_text='"2"', size_s=150)
A = ('small', [('R', 'ANOOP')]); I = ('small', [('G', 'ISMAIL')])
LINES = [
 (T[4], 1, [('big', [('W', 'റിയാദിലെ ഒരു factory.')])]),
 (T[5], 1, [('big', [('W', 'Access control, '), ('Y', '85,000 റിയാൽ.')])]),
 (T[6], 1, [('big', [('R', '3 ആഴ്ച silent.')])]),
 (T[7], 2, [A, ('big', [('W', '"Any update, sir?"')])]),
 (T[8], 2, [('big', [('W', '"Gentle reminder, sir."')])]),
 (T[9], 2, [('small', [('W', 'Message 8:')]), ('big', [('Y', '"Eid Mubarak, sir."')])]),
 (T[10], 2, [('big', [('R', 'Eid കഴിഞ്ഞിട്ട് 2 മാസം.')])]),
 (T[11], 3, [I, ('small', [('W', 'Message 10:')])]),
 (T[12], 3, [('big', [('G', '"Sir, just reply with a number:')])]),
 (T[13], 3, [('small', [('Y', '1 – '), ('W', 'Still interested, timing only')])]),
 (T[14], 3, [('small', [('Y', '2 – '), ('W', 'Budget is the issue')])]),
 (T[15], 3, [('small', [('Y', '3 – '), ('W', 'We chose another vendor"')])]),
 (T[16], 4, [I, ('big', [('Y', '"2." '), ('W', 'Budget.')])]),
 (T[17], 4, [('big', [('W', 'Payment '), ('G', '2 ഘട്ടമാക്കി.')])]),
 (T[18], 4, [('big', [('G', 'ആ മാസം തന്നെ PO.')])]),
 (T[19], 5, [('big', [('R', '"Update ഉണ്ടോ?" '), ('W', '= customer എഴുതേണ്ടി വരും.')])]),
 (T[20], 5, [('big', [('W', 'ഒരു number = '), ('G', '2 seconds.')])]),
 (T[21], 5, [('big', [('W', '"3" ആണെങ്കിലും, '), ('G', 'കാത്തിരിപ്പ് തീർന്നു.')])]),
 (T[22], 6, [('small', [('W', 'ആ message template വേണോ?')])]),
 (T[23], 6, [('big', [('Y', 'REPLY '), ('W', 'എന്ന് comment ചെയ്യൂ.')])]),
]
_S = 'stickers/'
def _end(i): return T[i][0] - 0.42
STICKERS = [
 (_S + 'chat.png', T[7][0] + 0.2, _end(9), 760, None, 170),
 (_S + 'moon.png', T[9][0] + 0.5, _end(11), 760, None, 170),
 (_S + 'chat.png', T[16][0] + 0.1, _end(17), 760, None, 160),
]
exec(open('reels/fu_v2/hook_fu.py').read())
