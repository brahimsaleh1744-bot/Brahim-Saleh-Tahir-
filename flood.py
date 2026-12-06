# ==============================================================================
"""FLOOD : 2-player implementation of the 'Flood' game"""
# ==============================================================================
__author__  = "Brahim Saleh Tahir (skeleton by Christophe Schlick)"
__version__ = "1.0"
__date__    = "2025-06-04"
# ==============================================================================
from ezTK import *
from random import randrange as rr
# ------------------------------------------------------------------------------
def config(rows=12, cols=18, colors=6, nameA='Player A', nameB='Player B'):
  """create the config window and pack the widgets"""
  
  global win; fontA, fontB = 'Arial 12', 'Arial 20 bold'
  
  try: win.exit()
  except: pass
  
  win = Win(title='FLOOD', op=2, grow=False) 
  
  Label(win,text='CONFIGURATION',bg='#000',fg='#fff',font=fontB, height=2)
  
  frame = Frame(win, fold=2, op=4, font=fontA)
  Label(frame, text='Name of player A :', width=18, anchor='SW', grow=False)
  win.playerA=Entry(frame,width=18,text=nameA)
  Label(frame, text='Name of player B: ', width=18, anchor='SW', grow=False)
  win.playerB=Entry(frame,width=18,text=nameB)
  Label(frame, text='Number of rows :', width=18, anchor='SW', grow=False)
  win.rowscale = Scale(frame, scale=(8, 24), length=200, flow='W', state=rows)
  Label(frame, text='Number of cols :', width=18, anchor='SW', grow=False)
  win.colscale = Scale(frame, scale=(8, 30), length=200, flow='W', state=cols)
  Label(frame, text='Number of colors :', width=18, anchor='SW', grow=False)
  win.colorsscale = Scale(frame, scale=(4, 8), length=200, flow='W', state=colors)
  
  Button(win, text='START', bg='#000',fg='#fff',font=fontB, height=2, command=game)
  win.loop()
  
# ------------------------------------------------------------------------------

def game():
  global win
  fontA, fontB = 'Arial 16 bold', 'Arial 36 bold'

  nameA = win.playerA.state
  nameB = win.playerB.state
  rows = win.rowscale.state
  cols = win.colscale.state
  colors = win.colorsscale.state
    
  win.exit()
    
  win = Win(title='FLOOD', flow='E', grow=False,key=on_key)

  colorset = ('red', 'green', 'blue', 'yellow',  'magenta','cyan','orange', 'gray')
  win.keysetA = ('A','Z','E','R','Q','S','D','F')
  win.keysetB = ('U','I','O','P','J','K','L','M')
  steps = int((rows+cols)*0.25+colors*2)
  win.keyestBoard = ('red', 'green', 'blue', 'yellow',  'magenta','cyan', 'orange', 'gray')
    
  win.colors = colorset[:colors]
  win.nb_colors = colors
    
  frameA = Frame(win, flow='SE', grow=False, font=fontA, op=2)
  Label(frameA, text=nameA, font=fontA, width=12, height=2)
  touchesA = Frame(frameA, fold=4, op=2, grow=False)
  for i in range(8):
    Label(touchesA, grow=False, text=win.keysetA, bg=colorset, border=1, width=5, height=2, state=i)
    
  frame_steps = Frame(frameA, flow='S', border=1, op=2)
  Label(frame_steps, text='Steps:', font=fontA, width=8)
  win.stepsA = Label(frame_steps, text=steps, font=fontB, height=2)
    
  frame_score = Frame(frameA, flow='S', border=1, op=2)
  Label(frame_score, text='Score:', font=fontA, width=8)
  win.scoreA=Label(frame_score, text=0, font=fontB, fg='black', height=2)

  win.grid=[[0 for x in range(cols)] for x in range(rows)]
    
  frameBoard = Frame(win, fold=cols ,flow='ES', anchor='C', op=1, grow=False)
  for loop in range(rows*cols):
    state=rr(0,colors)
    brick=Brick(frameBoard, width=40, height=40, border=1, bg=colorset, state=state, grow=False)
    win.grid[loop//cols][loop%cols]=brick            
    
  frameB = Frame(win, flow='NE', grow=False, font=fontA, op=2)
  Label(frameB,text=nameB, font=fontA, width=12, height=2)
    
  touchesB=Frame(frameB, grow=False, flow='ES', fold=4, op=2)
  for i in range(8):
    Label(touchesB, grow=False, text=win.keysetB, bg=colorset, border=1, width=5, height=2, state=i)
    
  frame_steps = Frame(frameB, flow='S', border=1, op=2)
  Label(frame_steps, text='Steps:', font=fontA, width=8)
  win.stepsB = Label(frame_steps, text=steps, font=fontB, height=2)
    
  frame_score = Frame(frameB, flow='S', border=1, op=2)
  Label(frame_score, text='Score:', font=fontA, width=8)
  win.scoreB=Label(frame_score, text=0, font=fontB, fg='black', height=2)

  win.names = [nameA, nameB]
  win.coordinates = [[0, 0], [rows-1, cols-1]]
  win.keyset = [list(win.keysetA)[:colors], list(win.keysetB)[:colors]]
  win.scores = [0, 0]
  win.steps = [steps, steps]
  win.score_labels = [win.scoreA, win.scoreB]
  win.step_labels = [win.stepsA, win.stepsB]
    
  win.rows, win.cols = rows, cols
  win.count = 0; win.finish_game = False
  
  win.loop()

# ------------------------------------------------------------------------------
def on_key(widget, code, mods):
  """callback function for all keyboard events"""
  key = code.upper()
  
  if win.finish_game : return
  if key not in win.keysetA[:win.nb_colors] + win.keysetB[:win.nb_colors]:
    return

  for touche in win.keyset:
    for letter in touche:
      if letter == key:
        index_color = touche.index(letter)
        player_index = win.keyset.index(touche)
        break
  
  if win.steps[player_index] <= 0: return
  
  seed_row, seed_col = win.coordinates[player_index]
  
  old_color = win.grid[seed_row][seed_col]['bg']
  new_color = win.colors[index_color]
  if old_color == new_color: return # same color: nothing to flood

  score = flood(seed_row, seed_col, old_color, new_color)
  
  win.score_labels[player_index]['text'] += score
  win.scores[player_index] += score
  win.step_labels[player_index]['text'] -= 1
  win.steps[player_index] -= 1

  if score >= (win.rows * win.cols) // 2:
    win.victoire = player_index
  elif win.steps[0] <= 0 and win.steps[1] <= 0: # no more moves: best score wins
    win.victoire = 0 if win.scores[0] >= win.scores[1] else 1
  else:
    return
  win.finish_game = True
  victory()

# ------------------------------------------------------------------------------
def flood(row, col, old, new):
  if row < 0 or row >= len(win.grid) or col < 0 or col >= len(win.grid[0]):
    return 0 
    
  if win.grid[row][col]['bg'] != old:
    return 0
    
  score = 1 
    
  win.grid[row][col]['bg'] = new
    
  score += flood(row+1, col, old, new) 
  score += flood(row-1, col, old, new)
  score += flood(row, col-1, old, new) 
  score += flood(row, col+1, old, new)

  return score
# ------------------------------------------------------------------------------
def victory():
  """play victory animation"""
  win.count += 1
  if win.count % 2 == 0 : 
    win.score_labels[win.victoire]['fg'] = 'white'
  else:
    win.score_labels[win.victoire]['fg'] = 'black'
  
  if win.count == 60 : on_restart(); return
  elif win.count < 60: win.after(150, victory)

# ------------------------------------------------------------------------------
def on_restart():
  global win; fontA, fontB = 'Arial 16 bold', 'Arial 24 bold'
  
  name = win.names[win.victoire]
  score = win.scores[win.victoire]
  
  win.exit()
  
  win = Win(title='RESTART', grow=False, op=2)
  winner = Frame(win, fold=1, width=15, op=4)
  Label(winner, text=f"Player {name} won !", width=20, font=fontA)
  Label(winner, text = f"Score : {score}", width=10, font=fontA)
  Button(winner, text="RESTART", font=fontA, border=1, height=2, command=config)
  
# ==============================================================================
if __name__ == "__main__":
  config()
# ==============================================================================

