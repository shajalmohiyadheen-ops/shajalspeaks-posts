import json as _j
T = _j.load(open(K + '/times_c.json'))
NSTEPS = 7
LABEL_RGB = (255, 255, 255)
BODY_END = T[-1][1] + 0.6
SLAM = T[1][1] - 0.35
TICKS = None
HOOK = dict(pill=None, a_text='DEAL LOST: WEEK 1', size_a=70, a_col='W',
            b_label='BOSS TOLD', b_static='WEEK 4', b_start=T[1][0] + 0.1,
            b_col0='W', b_col1='Y', label_size=56, label_col='W', label_y=840, b_y=960,
            slam_text='COST: SAR 60,000', size_s=96)
A = ('small', [('R', 'ANOOP')]); B = ('small', [('Y', 'BASHEER SIR')])
LINES = [
 (T[2], 1, [B, ('big', [('W', 'ആ 3 ആഴ്ചയിൽ project-ന് വേണ്ടി '), ('Y', '2 technicians-നെ '), ('W', 'നാട്ടിൽ നിന്ന് കൊണ്ടുവന്നു.')])]),
 (T[3], 1, [('big', [('W', 'റിയാദിലെ ഒരു university.')])]),
 (T[4], 1, [('big', [('W', 'CCTV: '), ('Y', '7 ലക്ഷം റിയാൽ.')])]),
 (T[5], 2, [('small', [('W', 'Customer phone-ൽ:')]), ('big', [('R', '"Sorry, ഞങ്ങൾ മറ്റൊരു vendor-നെ select ചെയ്തു."')])]),
 (T[6], 2, [A, ('big', [('W', '"ഒന്നുകൂടി try ചെയ്ത് തിരിച്ചുപിടിക്കാം. '), ('Y', 'എന്നിട്ട് പറയാം."')])]),
 (T[7], 3, [A, ('small', [('W', '3 ആഴ്ചയും weekly meeting-ൽ:')]), ('big', [('G', '"Positive ആണ്, sir."')])]),
 (T[8], 3, [('big', [('W', 'സത്യമായിരുന്നു.')])]),
 (T[9], 3, [('big', [('R', 'Competitor-ന് positive.')])]),
 (T[10], 4, [('big', [('W', 'Visa, ticket, room, salary: '), ('R', '60,000 റിയാൽ.')])]),
 (T[11], 4, [('big', [('R', 'Project ഇല്ല.')])]),
 (T[12], 5, [B, ('big', [('W', 'ദേഷ്യപ്പെട്ടില്ല.')])]),
 (T[13], 5, [('small', [('W', 'ഒന്ന് മാത്രം പറഞ്ഞു:')])]),
 (T[14], 5, [('big', [('Y', '"അന്ന് തന്നെ പറഞ്ഞിരുന്നെങ്കിൽ നമ്മൾ ഒരുമിച്ച് എന്തെങ്കിലും ചെയ്തേനെ."')])]),
 (T[15], 6, [('big', [('G', 'Bad news അന്ന് തന്നെ പറയുക.')])]),
 (T[16], 6, [('big', [('W', 'വൈകും തോറും '), ('R', 'വില കൂടും.')])]),
 (T[17], 7, [('small', [('W', 'Lost deal report-ന്റെ 1-page format വേണോ?')])]),
 (T[18], 7, [('big', [('Y', 'TRUTH '), ('W', 'എന്ന് comment ചെയ്യൂ.')])]),
 (T[19], 7, [('big', [('G', 'ഞാൻ DM ചെയ്യാം.')])]),
]
_S = 'stickers/'
def _end(i): return T[i][0] - 0.42
STICKERS = [
 (_S + 'cctv_dome.png', T[4][0] + 0.1, _end(5), 780, None, 170),
]
exec(open('reels/fu_v2/hook_fu.py').read())
