import json as _j
T = _j.load(open(K + '/times_c.json'))
NSTEPS = 13
LABEL_RGB = (255, 255, 255)
BODY_END = T[-1][1] + 0.6
SLAM = T[1][0] + 0.1
_BS = T[0][0] + 1.2
TICKS = None
HOOK = dict(pill=None, a_text='HIS HAPPIEST CUSTOMER', size_a=70, a_col='Y',
            b_label='CUT THE', b_static='RIBBON', b_start=_BS,
            b_col0='W', b_col1='W', label_size=64, label_col='W', label_y=840,
            slam_text='FOR THE COMPETITOR', size_s=84)
LINES = [
 (T[2], 1, [('big', [('W', 'Customer Anoop-നെ മാറ്റിയിട്ടില്ല. '), ('G', 'ഇന്നും happy ആണ്.')])]),
 (T[3], 1, [('big', [('Y', 'പിന്നെ എങ്ങനെ?')])]),
 (T[4], 2, [('big', [('W', 'ദമ്മാമിലെ ഒരു logistics company. '), ('Y', 'Owner Abdullah sir.')])]),
 (T[5], 2, [('big', [('W', '5 വർഷം. '), ('G', 'ഒരു complaint പോലും ഇല്ല.')])]),
 (T[6], 2, [('big', [('W', 'Anoop-നെ '), ('Y', '"habibi" '), ('W', 'എന്നാണ് വിളിക്കുന്നത്.')])]),
 (T[7], 3, [('small', [('W', 'എല്ലാ വർഷവും renewal day.')])]),
 (T[8], 3, [('big', [('W', 'Arabic coffee. Dates. Cheque. Thank you. '), ('R', 'Bye.')])]),
 (T[9], 4, [('big', [('W', '5 വർഷം. ഏകദേശം '), ('Y', '200 dates.')])]),
 (T[10], 4, [('big', [('W', 'Anoop-ന്റെ '), ('R', 'sugar കൂടി.')])]),
 (T[11], 4, [('big', [('W', 'Referral: '), ('R', 'പൂജ്യം.')])]),
 (T[12], 5, [('small', [('W', 'Anoop-ന്റെ theory:')]), ('big', [('Y', '"Happy customer തനിയെ പറയും."')])]),
 (T[13], 5, [('big', [('W', 'Abdullah sir happy ആയിരുന്നു. Dates-ഉം തന്നു.')])]),
 (T[14], 5, [('big', [('R', 'ആരോടും പറഞ്ഞില്ല.')])]),
 (T[15], 6, [('small', [('W', 'ഒരു ദിവസം LinkedIn-ൽ ഒരു photo.')])]),
 (T[16], 6, [('big', [('W', 'Abdullah sir-ന്റെ ഏറ്റവും അടുത്ത friend-ന്റെ '), ('Y', 'പുതിയ warehouse.')])]),
 (T[17], 6, [('big', [('Y', '4 ലക്ഷം റിയാലിന്റെ system. '), ('R', 'Competitor-ന്റെ logo.')])]),
 (T[18], 7, [('big', [('W', 'Chief guest: '), ('R', 'Abdullah sir.')])]),
 (T[19], 7, [('big', [('W', 'Photo-ക്ക് 47 likes. '), ('Y', 'ഒന്ന് Anoop-ന്റേത്.')])]),
 (T[20], 7, [('big', [('W', 'Reflex ആയി അടിച്ചുപോയി.')])]),
 (T[21], 8, [('big', [('R', 'Competitor ചോദിച്ചു.')])]),
 (T[22], 8, [('big', [('R', 'Anoop ചോദിച്ചില്ല.')])]),
 (T[23], 9, [('small', [('W', 'അടുത്ത ആഴ്ച Abdullah sir വിളിച്ചു:')])]),
 (T[24], 9, [('big', [('W', '"Habibi, എന്റെ friend-ന്റെ പുതിയ system-ന് '), ('Y', 'AMC ചെയ്യാമോ?')])]),
 (T[25], 9, [('big', [('R', 'Competitor-ന്റേതാണ്. '), ('W', 'പക്ഷേ നീ നല്ലവനാണ്."')])]),
 (T[26], 10, [('small', [('W', 'Ismail-ന്റെ customer renew ചെയ്ത ദിവസം.')])]),
 (T[27], 10, [('small', [('W', 'Coffee കഴിഞ്ഞു. Cheque കൈയിൽ.')])]),
 (T[28], 10, [('small', [('W', 'Ismail ഒരു ചോദ്യം ചോദിച്ചു:')])]),
 (T[29], 10, [('big', [('G', '"Sir, ഇതേ problem ഉള്ള വേറെ ആരെങ്കിലും അറിയാമോ?"')])]),
 (T[30], 11, [('big', [('W', 'Customer phone എടുത്തു.')])]),
 (T[31], 11, [('big', [('W', 'അവിടെ ഇരുന്ന് തന്നെ '), ('G', '3 പേരെ വിളിച്ചു.')])]),
 (T[32], 12, [('big', [('W', 'Happy customer തനിയെ പറയില്ല. '), ('G', 'ചോദിക്കണം.')])]),
 (T[33], 12, [('small', [('Y', 'Handover, payment, renewal:')]), ('big', [('W', 'അവർ ഏറ്റവും happy ആകുന്ന ദിവസം.')])]),
 (T[34], 13, [('small', [('W', 'Referral ചോദിക്കാനുള്ള 3 lines വേണോ?')])]),
 (T[35], 13, [('big', [('Y', 'REFER '), ('W', 'എന്ന് comment ചെയ്യൂ.')])]),
 (T[36], 13, [('big', [('G', 'ഞാൻ DM ചെയ്യാം.')])]),
]
_S = 'stickers/'
def _end(i): return T[i][0] - 0.42
STICKERS = [
 (_S + 'rewind.png', T[22][1] + 0.05, T[23][0] - 0.12, 880, 247, 150, 'blink'),
 (_S + 'coffee.png', T[8][0] + 0.1, _end(9), 300, None, 200),
 (_S + 'palm.png', T[8][0] + 0.85, _end(9), 540, None, 180),
 (_S + 'wave.png', T[8][1] - 0.45, _end(9), 780, None, 200),
 (_S + 'palm.png', T[9][0] + 0.9, _end(12), 400, None, 190),
 (_S + 'candy.png', T[10][0] + 0.3, _end(12), 680, None, 210),
 (_S + 'like.png', T[20][0] + 0.15, _end(21), 540, None, 200),
 (_S + 'phone.png', T[24][0] + 0.1, _end(26), 540, None, 200),
 (_S + 'phone.png', T[31][0] + 1.0, _end(32), 320, None, 180),
 (_S + 'phone.png', T[31][0] + 1.35, _end(32), 540, None, 180),
 (_S + 'phone.png', T[31][0] + 1.7, _end(32), 760, None, 180),
]
exec(open('reels/fu_v2/hook_fu.py').read())
