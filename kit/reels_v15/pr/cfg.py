import json as _j
T = _j.load(open(K + '/times_c.json'))
NSTEPS = 6
LABEL_RGB = (255, 255, 255)
BODY_END = T[-1][1] + 0.6
SLAM = T[2][1] - 0.35
TICKS = None
HOOK = dict(pill=None, a_text='CUSTOMER: "TOO EXPENSIVE"', size_a=70, a_col='W', b_label='ANOOP:', b_static='−20%', b_start=T[2][0] + 0.1, b_col0='W', b_col1='Y', label_size=56, label_col='W', label_y=840, b_y=960, slam_text='STILL NO ORDER', size_s=96)
A = ('small', [('R', 'ANOOP')]); I = ('small', [('G', 'ISMAIL')])
LINES = [
 (T[3], 1, [('big', [('W', 'ജിദ്ദയിലെ ഒരു hotel.')])]),
 (T[4], 1, [('big', [('W', 'CCTV upgrade, 2 ലക്ഷം റിയാൽ.')])]),
 (T[5], 2, [A, ('big', [('W', 'ആദ്യം 15%. പിന്നെ 5% കൂടി.')])]),
 (T[6], 2, [('big', [('W', 'Customer: "Thank you. Will check."')])]),
 (T[7], 2, [A, ('big', [('W', 'Margin check ചെയ്തു.')])]),
 (T[8], 2, [('big', [('W', 'Check ചെയ്യാൻ ഒന്നും ബാക്കിയില്ല.')])]),
 (T[9], 3, [I, ('big', [('G', 'Price കുറച്ചില്ല.')])]),
 (T[10], 3, [('big', [('G', '"Sir, എന്തിനോട് compare ചെയ്യുമ്പോഴാണ് കൂടുതൽ?"')])]),
 (T[11], 4, [('big', [('W', 'മറ്റേ quotation-ൽ recording 30 ദിവസം.')])]),
 (T[12], 4, [I, ('big', [('G', 'ഈ quotation-ൽ 90.')])]),
 (T[13], 4, [('big', [('G', 'രണ്ടും side by side വെച്ചു.')])]),
 (T[14], 4, [('big', [('G', 'Order കിട്ടി.')])]),
 (T[15], 5, [('big', [('Y', '"വില കൂടുതലാണ്" = ഉത്തരം അല്ല. ചോദ്യം.')])]),
 (T[16], 5, [('big', [('Y', 'Discount-ന് മുമ്പ്: "എന്തിനോട് compare ചെയ്യുമ്പോൾ, sir?"')])]),
 (T[17], 6, [('big', [('W', '3 മറുപടികൾ വേണോ?')])]),
 (T[18], 6, [('big', [('Y', 'PRICE '), ('W', 'എന്ന് comment ചെയ്യൂ.')])]),
]
_S = 'stickers/'
def _end(i): return T[i][0] - 0.42
STICKERS = [(_S + 'cctv_dome.png', T[4][0] + 0.1, _end(5), 780, None, 170)]
exec(open('reels/fu_v2/hook_fu.py').read())
