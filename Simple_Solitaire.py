import tkinter as tk
from tkinter import messagebox
import random as R
from collections import deque
S=['♠','♥','♦','♣']
RANKS=['A','2','3','4','5','6','7','8','9','10','J','Q','K']
C={'♠':'black','♣':'black','♥':'red','♦':'red'}
class Card:
    __slots__=('r','s','f')
    def __init__(s,r,su,f=0):s.r=r;s.s=su;s.f=f
    def c(s):return C[s.s]
class Deck:
    def __init__(s):s.c=[Card(r,su)for su in S for r in RANKS];R.shuffle(s.c)
    def d(s):return s.c.pop()if s.c else None
class Game:
    def __init__(s):
        s.tb=[[]for _ in range(7)];s.fd={su:[]for su in S};s.w=[];s.st=[];s.h=deque(maxlen=50)
        s._rec();s.ng()
    def _rec(s):
        import copy;st={'tb':[p[:]for p in s.tb],'fd':{su:f[:]for su,f in s.fd.items()},'w':s.w[:],'st':s.st[:]};s.h.append(st)
    def undo(s):
        if len(s.h)>1:s.h.pop();st=s.h[-1];s.tb=[p[:]for p in st['tb']];s.fd={su:f[:]for su,f in st['fd'].items()};s.w=st['w'][:];s.st=st['st'][:];return 1
        return 0
    def ng(s):
        d=Deck();s.tb=[[]for _ in range(7)]
        for i in range(7):
            for j in range(i+1):c=d.d();c.f=(j==i);s.tb[i].append(c)
        s.st=[d.d()for _ in range(len(d.c))];s.w=[];s.fd={su:[]for su in S};s.h.clear();s._rec()
    def can_tb(s,c,t):return(t and t[-1].f and RANKS.index(c.r)==RANKS.index(t[-1].r)-1 and c.c()!=t[-1].c())if t else c.r=='K'
    def can_fd(s,c,su):p=s.fd[su];return(p and RANKS.index(c.r)==RANKS.index(p[-1].r)+1 and c.s==su)if p else c.r=='A'
    def draw(s):
        if s.st:c=s.st.pop();c.f=1;s.w.append(c);s._rec();return 1
        elif s.w:s.st=s.w[::-1];[setattr(c,'f',0)for c in s.st];s.w=[];s._rec();return 1
        return 0
    def won(s):return all(len(p)==13 for p in s.fd.values())
class GUI:
    def __init__(s,r):
        s.r=r;r.title("Klondike Solitaire");r.configure(bg='#0a7a3a');s.g=Game();s.dg={'x':0,'y':0,'src':None,'cs':[]}
        s.cv=tk.Canvas(r,width=800,height=550,bg='#0a7a3a',highlightthickness=0);s.cv.pack(pady=10)
        s._ui();s._dr()
    def _ui(s):
        f=tk.Frame(s.r,bg='#0a7a3a');f.pack(pady=5)
        tk.Button(f,text="New",command=s.ng).pack(side='left',padx=3)
        tk.Button(f,text="Undo",command=s.undo).pack(side='left',padx=3)
        tk.Button(f,text="Hint",command=s.hint).pack(side='left',padx=3)
        s.sts=tk.StringVar(value="Click stock");tk.Label(s.r,textvariable=s.sts,bg='#0a7a3a',fg='white',font=('Arial',10)).pack()
        s.cv.bind("<Button-1>",s.cl);s.cv.bind("<B1-Motion>",s.dr);s.cv.bind("<ButtonRelease-1>",s.dp);s.cv.bind("<Double-1>",s.db)
    def _dc(s,x,y,c,fd=0):
        if c.f and not fd:
            col='red'if c.c()=='red'else'black';s.cv.create_rectangle(x,y,x+70,y+100,fill='white',outline='black')
            s.cv.create_text(x+5,y+5,text=c.r,anchor='nw',font=('Arial',12,'bold'),fill=col)
            s.cv.create_text(x+65,y+95,text=c.s,anchor='se',font=('Arial',16),fill=col)
        else:s.cv.create_rectangle(x,y,x+70,y+100,fill='#1a5a2a',outline='white');s.cv.create_text(x+35,y+50,text="🂠",font=('Arial',20),fill='white')
    def _dr(s):
        s.cv.delete("all");x,y=20,20
        if s.g.st:s.cv.create_rectangle(x,y,x+70,y+100,fill='#1a5a2a',outline='white',width=2);s.cv.create_text(x+35,y+50,text="🂠",font=('Arial',24),fill='white')
        else:s.cv.create_rectangle(x,y,x+70,y+100,fill='#0a5a1a',outline='gray',dash=(3,3))
        s.cv.create_text(x+35,y-5,text="Stock",fill='white',font=('Arial',9));wx=x+90
        if s.g.w:s._dc(wx,y,s.g.w[-1])
        if len(s.g.w)>1:s._dc(wx-5,y-3,s.g.w[-2],fd=1)
        else:s.cv.create_rectangle(wx,y,wx+70,y+100,fill='#0a5a1a',outline='gray',dash=(3,3))
        s.cv.create_text(wx+35,y-5,text="Waste",fill='white',font=('Arial',9));fx=300
        for i,su in enumerate(S):
            px=fx+i*90;p=s.g.fd[su]
            if p:s._dc(px,y,p[-1])
            else:s.cv.create_rectangle(px,y,px+70,y+100,fill='#0a5a1a',outline='gray',dash=(3,3));s.cv.create_text(px+35,y+50,text=su,font=('Arial',20),fill='gray')
            s.cv.create_text(px+35,y-5,text=su,fill='white',font=('Arial',9))
        tx,ty=20,140
        for i,p in enumerate(s.g.tb):
            px=tx+i*80
            if p:
                for j,c in enumerate(p):s._dc(px,ty+j*25,c)
            else:s.cv.create_rectangle(px,ty,px+70,ty+100,fill='#0a5a1a',outline='gray',dash=(3,3))
        if s.g.won():s.cv.create_text(400,250,text="YOU WIN!",fill='gold',font=('Arial',36,'bold'))
    def _gc(s,x,y):
        if 20<=x<=90 and 20<=y<=120:return('stock',0)
        wx=110
        if wx<=x<=wx+70 and 20<=y<=120:return('waste',-1)
        fx=300
        for i,_ in enumerate(S):
            if fx<=x<=fx+70 and 20<=y<=120:return('foundation',i)
            fx+=90
        tx=20
        for i in range(7):
            p=s.g.tb[i];py=140
            if p:
                for j,c in enumerate(p):
                    if tx<=x<=tx+70 and py+j*25<=y<=py+j*25+100:
                        if j==len(p)-1 or c.f:return('tableau',(i,j))
            elif tx<=x<=tx+70 and 140<=y<=240:return('tableau',(i,-1))
            tx+=80
        return(None,None)
    def cl(s,e):
        a,i=s._gc(e.x,e.y)
        if a=='stock':s.g.draw();s._dr()
        elif a=='waste'and s.g.w:s.dg['src']=('waste',-1);s.dg['cs']=[s.g.w[-1]];s.dg['x'],s.dg['y']=e.x,e.y
        elif a=='tableau':
            pi,ci=i;p=s.g.tb[pi]
            if ci>=0 and p[ci].f:s.dg['src']=('tableau',pi,ci);s.dg['cs']=p[ci:];s.dg['x'],s.dg['y']=e.x,e.y
        elif a=='foundation':
            su=S[i];p=s.g.fd[su]
            if p:s.dg['src']=('foundation',i);s.dg['cs']=[p[-1]];s.dg['x'],s.dg['y']=e.x,e.y
    def dr(s,e):
        if not s.dg['cs']:return
        s.cv.delete("drag")
        for j,c in enumerate(reversed(s.dg['cs'])):s._dc(e.x,e.y+j*25,c);s.cv.addtag_withtag("drag","current")
    def dp(s,e):
        s.cv.delete("drag")
        if not s.dg['cs']:return
        ta,ti=s._gc(e.x,e.y);src=s.dg['src'];cs=s.dg['cs'];mv=0
        if ta=='tableau'and src[0]in('tableau','waste','foundation'):
            pi=ti[0];t=s.g.tb[pi]
            if s.g.can_tb(cs[0],t):
                if src[0]=='tableau':sp=s.g.tb[src[1]];mc=sp[src[2]:];s.g.tb[pi].extend(mc);del sp[src[2]:];sp and not sp[-1].f and setattr(sp[-1],'f',1)
                elif src[0]=='waste':s.g.tb[pi].append(s.g.w.pop())
                elif src[0]=='foundation':s.g.tb[pi].append(s.g.fd[S[src[1]]].pop())
                mv=1
        elif ta=='foundation'and len(cs)==1:
            su=S[ti]
            if s.g.can_fd(cs[0],su):
                if src[0]=='tableau':sp=s.g.tb[src[1]];s.g.fd[su].append(sp.pop());sp and not sp[-1].f and setattr(sp[-1],'f',1)
                elif src[0]=='waste':s.g.fd[su].append(s.g.w.pop())
                elif src[0]=='foundation'and src[1]!=ti:s.g.fd[su].append(s.g.fd[S[src[1]]].pop())
                mv=1
        if mv:s.g._rec()
        s.dg['cs']=[];s.dg['src']=None;s._dr()
        if s.g.won():messagebox.showinfo("Victory!","You win!")
    def db(s,e):
        a,i=s._gc(e.x,e.y)
        if a=='tableau':
            pi,ci=i;p=s.g.tb[pi]
            if ci>=0 and p[ci].f:
                c=p[ci]
                if s.g.can_fd(c,c.s):s.g.fd[c.s].append(p.pop(ci));p and ci==len(p)and not p[-1].f and setattr(p[-1],'f',1);s.g._rec();s._dr()
        elif a=='waste'and s.g.w:
            c=s.g.w[-1]
            if s.g.can_fd(c,c.s):s.g.fd[c.s].append(s.g.w.pop());s.g._rec();s._dr()
    def ng(s):s.g.ng();s._dr();s.sts.set("New game")
    def undo(s):s.sts.set("Undo"if s.g.undo()else"Nothing to undo");s._dr()
    def hint(s):
        for p in s.g.tb:
            if p and p[-1].f:
                c=p[-1]
                for su in S:
                    if s.g.can_fd(c,su):s.sts.set(f"Move {c} to {su}");return
        if s.g.w:
            c=s.g.w[-1]
            for su in S:
                if s.g.can_fd(c,su):s.sts.set(f"Move {c} from waste to {su}");return
        s.sts.set("No obvious move")
if __name__=="__main__":r=tk.Tk();GUI(r);r.mainloop()

