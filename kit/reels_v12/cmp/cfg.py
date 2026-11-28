import json as _j
T = _j.load(open(K + '/times_c.json'))
NSTEPS = 11
Y0_STEP = {7: 480}
LABEL_RGB = (255, 255, 255)
BODY_END = T[-1][1] + 0.6
SLAM = T[1][0] + 0.1
_BS = T[0][0] + 0.45
TICKS = (_BS + 0.1, SLAM - 0.1)
HOOK = dict(pill=None, a_text='BLAMED THE COMPETITOR', size_a=70, a_col='Y',
            b_label='FOR', b_from=0, b_to=10, b_fmt=lambda v: f'{int(round(v))} MINUTES', b_start=_BS,
            b_col0='W', b_col1='R', label_size=52, label_col='R', label_y=840,
            slam_text='ORDER: COMPETITOR', size_s=88)
LINES = [
 (T[2], 1, [('big', [('W', 'റിയാദിലെ ഒരു retail chain. '), ('Y', '8 branches.')])]),
 (T[3], 1, [('big', [('Y', '3.2 ലക്ഷം റിയാൽ.')])]),
 (T[4], 1, [('big', [('W', 'Anoop-ന്റെ career-ലെ '), ('Y', 'ഏറ്റവും വലിയ deal.')])]),
 (T[5], 2, [('small', [('W', 'Anoop:')]), ('big', [('R', '"Sir, ആ competitor-ന്റെ camera രാത്രി ഒന്നും കാണില്ല."')])]),
 (T[6], 3, [('big', [('W', 'Customer phone എടുത്തു. '), ('Y', 'ഒരു video.')])]),
 (T[7], 3, [('big', [('W', 'ഇന്നലെ രാത്രി 2 മണി. '), ('R', 'ഒരു കള്ളൻ.')])]),
 (T[8], 4, [('big', [('W', 'മുഖം '), ('G', 'clear.')])]),
 (T[9], 4, [('big', [('W', 'മീശ പോലും '), ('G', 'clear.')])]),
 (T[10], 4, [('big', [('W', 'കള്ളന്റെ watch-ലെ time പോലും clear: '), ('Y', '2:07.')])]),
 (T[11], 5, [('small', [('W', 'Anoop:')]), ('big', [('R', '"...sir, അത് day mode ആയിരിക്കും."')])]),
 (T[12], 5, [('small', [('W', 'Customer:')]), ('big', [('Y', '"രാത്രി 2 മണിക്ക്?"')])]),
 (T[13], 6, [('big', [('R', 'Meeting അവിടെ തീർന്നു.')])]),
 (T[14], 6, [('big', [('W', 'Security Anoop-നെ പുറത്തേക്ക് കൊണ്ടുപോയി.')])]),
 (T[15], 6, [('big', [('W', 'ആ camera-യുടെ മുന്നിലൂടെ.')])]),
 (T[16], 6, [('big', [('W', 'Recording: '), ('G', 'crystal clear.')])]),
 (T[17], 7, [('big', [('W', 'Anoop car-ൽ ഇരുന്നു. '), ('R', 'Engine start ചെയ്തില്ല.')])]),
 (T[18], 7, [('small', [('W', 'Wife-ന്റെ message:')]), ('big', [('Y', '"Order കിട്ടിയോ?')])]),
 (T[19], 7, [('big', [('Y', 'മോൾ ചോദിക്കുന്നു, ഈ വർഷം നാട്ടിൽ വരുമോ എന്ന്."')])]),
 (T[20], 7, [('big', [('R', 'Anoop reply ചെയ്തില്ല.')])]),
 (T[21], 8, [('small', [('W', 'അടുത്ത മാസം, മറ്റൊരു customer Ismail-നോട് അതേ ചോദ്യം:')])]),
 (T[22], 8, [('big', [('W', '"അവരെക്കാൾ നിങ്ങൾ എങ്ങനെ better?"')])]),
 (T[23], 9, [('small', [('W', 'Ismail ചിരിച്ചു:')]), ('big', [('G', '"അവർ നല്ല company ആണ്, sir.')])]),
 (T[24], 9, [('big', [('G', 'പക്ഷേ മൂന്ന് കാര്യങ്ങളിൽ ഞങ്ങൾ വ്യത്യസ്തരാണ്."')])]),
 (T[25], 9, [('big', [('W', 'Customer '), ('G', 'pen എടുത്തു.')])]),
 (T[26], 10, [('small', [('W', 'Competitor-നെ കുറ്റം പറഞ്ഞാൽ customer കേൾക്കുന്നത് ഒന്ന് മാത്രം:')])]),
 (T[27], 10, [('big', [('R', '"നാളെ ഇയാൾ എന്നെക്കുറിച്ചും ഇങ്ങനെ പറയും."')])]),
 (T[28], 11, [('small', [('W', 'Competitor-നെക്കുറിച്ച് ചോദിച്ചാൽ പറയേണ്ട 3 മറുപടികൾ വേണോ?')])]),
 (T[29], 11, [('big', [('Y', 'COMPARE '), ('W', 'എന്ന് comment ചെയ്യൂ.')])]),
 (T[30], 11, [('big', [('G', 'ഞാൻ DM ചെയ്യാം.')])]),
]
_S = 'stickers/'
def _end(i): return T[i][0] - 0.42
STICKERS = [
 (_S + 'rewind.png', T[20][1] + 0.05, T[21][0] - 0.12, 880, 247, 150, 'blink'),
 (K + '/assets/thief_bust.png', T[7][0] + 1.0, _end(8), 540, 1085, 320),
 (K + '/assets/thief_face.png', T[8][0] + 0.05, T[9][0] + 0.05, 540, 1110, 386, 'card'),
 (K + '/assets/thief_mo.png', T[9][0] + 0.05, _end(11), 540, 1110, 736, 'card'),
 (_S + 'watch.png', T[10][0] + 1.3, _end(11), 900, 950, 130),
 (_S + 'sun.png', T[11][0] + 0.55, T[12][0] + 0.25, 540, None, 220),
 (_S + 'moon.png', T[12][0] + 0.3, _end(13), 540, None, 220),
 (_S + 'rec.png', T[16][0] + 0.05, _end(17), 880, 247, 190, 'blink'),
 (_S + 'pen.png', T[25][0] + 0.2, _end(26), 540, None, 210),
]
exec(open('reels/fu_v2/hook_fu.py').read())
