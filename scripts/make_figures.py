"""Reproduce the exact mathematical illustrations in the textbook."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#133d57','text.color':'#133d57','axes.titleweight':'bold'})
blue='#116d98';green='#227a48';red='#b63e32'
def save(fig,name):
 fig.savefig(OUT/(name+'.png'),dpi=200,bbox_inches='tight',facecolor='white');fig.savefig(OUT/(name+'.pdf'),bbox_inches='tight',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4));pos={'A':(0,0),'B':(2,1.5),'C':(2,-1.5),'D':(4,0)}
for a,b,w in [('A','B',4),('A','C',2),('B','C',1),('B','D',5),('C','D',8)]:
 x,y=pos[a];u,v=pos[b];ax.plot([x,u],[y,v],color='#7b8d95',lw=2,zorder=1);ax.text((x+u)/2,(y+v)/2,str(w),ha='center',va='center',bbox=dict(facecolor='white',edgecolor='none',pad=5),fontsize=14)
for name,(x,y) in pos.items():
 ax.scatter([x],[y],s=900,c=blue,zorder=3);ax.text(x,y,name,ha='center',va='center',color='white',weight='bold',fontsize=16,zorder=4)
ax.set_aspect('equal');ax.set_xlim(-.5,4.5);ax.set_ylim(-2,2);ax.axis('off');save(fig,'route-network')
fig,ax=plt.subplots(figsize=(7,4));t=np.linspace(0,6,100);v=4+2*t;ax.fill_between(t,0,v,color='#d9edf5');ax.plot(t,v,color=blue,lw=3);ax.set(xlabel='Time (s)',ylabel='Velocity (m/s)',xlim=(0,6.6),ylim=(0,18),xticks=range(7),yticks=range(0,19,2));ax.text(3,5,'Displacement = 60 m',ha='center');ax.grid(alpha=.2);save(fig,'velocity-time')
fig,ax=plt.subplots(figsize=(7,3.8));t=np.linspace(0,2,200);x=10*np.sqrt(3)*t;y=10*t-5*t*t;ax.plot(x,y,color=blue,lw=3);ax.scatter([0,10*np.sqrt(3),20*np.sqrt(3)],[0,5,0],color=green,s=45);ax.set(xlabel='Horizontal distance (m)',ylabel='Height (m)',xlim=(-1,36),ylim=(-.2,6));ax.grid(alpha=.2);save(fig,'projectile')
fig,ax=plt.subplots(figsize=(7,4));t=np.linspace(0,30,200);k=math.log(1.5)/5;y=20+60*np.exp(-k*t);ax.plot(t,y,color=red,lw=3,label='Fitted model');ax.axhline(20,color='#5c6870',ls='--',label='Room temperature');ax.scatter([0,5,10],[80,60,20+60*4/9],color=blue,s=40);ax.set(xlabel='Time (minutes)',ylabel='Temperature (°C)',xlim=(0,30),ylim=(0,85));ax.grid(alpha=.2);ax.legend(frameon=False);save(fig,'cooling')
# Forces on a box: use named arrows, not colour alone.
from matplotlib.patches import Rectangle
fig,ax=plt.subplots(figsize=(6,4));ax.add_patch(Rectangle((-0.55,-0.35),1.1,.7,facecolor='#e4edf1',edgecolor=blue,lw=2));ax.plot([-2,2],[-.36,-.36],color='#4e5e67',lw=2)
for end,label,xy in [((0,1.6),'Reaction R',(0,1.85)),((0,-1.7),'Weight mg',(0,-1.95)),((2,0),'Pull 20 N',(1.55,.3)),((-1.4,0),'Friction 5 N',(-1.6,.3))]:
 ax.annotate('',xy=end,xytext=(0,0),arrowprops={'arrowstyle':'->','lw':2.5,'color':blue});ax.text(*xy,label,ha='center',va='center')
ax.set(xlim=(-2.8,2.8),ylim=(-2.2,2.2));ax.set_aspect('equal');ax.axis('off');save(fig,'free-body')
fig,ax=plt.subplots(figsize=(7,4));pos={'S':(0,0),'A':(2,1.2),'B':(2,-1.2),'C':(4,0),'T':(6,0)}
for a,b,w in [('S','A',3),('S','B',2),('A','C',4),('B','C',2),('C','T',1)]:
 x,y=pos[a];u,v=pos[b];col=red if (a,b) in [('S','A'),('A','C'),('C','T')] else '#5c6e78';ax.annotate('',xy=(u,v),xytext=(x,y),arrowprops={'arrowstyle':'->','shrinkA':18,'shrinkB':18,'lw':2.5,'color':col});ax.text((x+u)/2,(y+v)/2+.14,str(w)+' h',ha='center',bbox=dict(facecolor='white',edgecolor='none',pad=2))
for name,(x,y) in pos.items():ax.scatter([x],[y],s=700,c=blue,zorder=3);ax.text(x,y,name,ha='center',va='center',color='white',weight='bold',zorder=4)
ax.text(3,-1.9,'Critical path: S, A, C, T = 8 hours',ha='center',color=red,weight='bold');ax.set(xlim=(-.5,6.6),ylim=(-2.2,1.8));ax.set_aspect('equal');ax.axis('off');save(fig,'project-network')
fig,ax=plt.subplots(figsize=(6,4.4));tt,yy=np.meshgrid(np.linspace(0,4,13),np.linspace(-.5,3.2,13));slope=yy*(2-yy);norm=np.sqrt(1+slope*slope);ax.quiver(tt,yy,1/norm,slope/norm,color='#9aa8ad',pivot='middle',headwidth=0,headlength=0,headaxislength=0,scale=28,width=.003)
t=np.linspace(0,4,100)
for y0,col in [(.2,blue),(1,green),(3,red)]:
 a=(2-y0)/y0;y=2/(1+a*np.exp(-2*t));ax.plot(t,y,color=col,lw=2,label='Initial value '+str(y0))
ax.axhline(2,color='#50616b',ls='--',lw=1);ax.axhline(0,color='#50616b',ls='--',lw=1);ax.set(xlabel='Time t',ylabel='Amount y',xlim=(0,4),ylim=(-.5,3.2));ax.legend(fontsize=10,frameon=False,loc='center right');save(fig,'slope-field')
fig,ax=plt.subplots(figsize=(6,4));ang=np.linspace(0,2*np.pi,200);ax.plot(np.cos(ang),np.sin(ang),color='#90a2ac',ls='--');ax.scatter([0,0],[1,-1],s=90,c=blue)
ax.annotate('',xy=(0,0.2),xytext=(0,1),arrowprops={'arrowstyle':'->','lw':2,'color':blue});ax.annotate('',xy=(.25,.25),xytext=(.25,1),arrowprops={'arrowstyle':'->','lw':2,'color':red});ax.text(-.18,.5,'T',ha='right');ax.text(.42,.55,'mg')
ax.annotate('',xy=(0,-.2),xytext=(0,-1),arrowprops={'arrowstyle':'->','lw':2,'color':blue});ax.annotate('',xy=(.25,-1.7),xytext=(.25,-1),arrowprops={'arrowstyle':'->','lw':2,'color':red});ax.text(-.18,-.5,'T',ha='right');ax.text(.42,-1.5,'mg');ax.text(-2.2,1.12,'Top',weight='bold');ax.text(-2.2,.88,'Inward is down',fontsize=11);ax.text(-2.2,-1.1,'Bottom',weight='bold');ax.text(-2.2,-1.34,'Inward is up',fontsize=11);ax.scatter([0],[0],s=18,c='#60737c');ax.set_aspect('equal');ax.set(xlim=(-2.6,1.8),ylim=(-1.9,1.45));ax.axis('off');save(fig,'vertical-circle')
fig,ax=plt.subplots(figsize=(6,4.2));theta=np.pi/6;u=np.array([np.cos(theta),np.sin(theta)]);n=np.array([-np.sin(theta),np.cos(theta)]);ax.plot([-2*u[0],2*u[0]],[-2*u[1],2*u[1]],color='#5c6870',lw=2);ax.scatter([0],[0],s=180,c=blue,zorder=3)
for v,label in [(1.4*n,'Reaction R'),(np.array([0,-1.7]),'Weight mg'),(1.3*u,'Friction')]:
 ax.annotate('',xy=v,xytext=(0,0),arrowprops={'arrowstyle':'->','lw':2,'color':blue});ax.text(v[0]+.05,v[1]+(.25 if label!='Weight mg' else -.18),label,ha='center',fontsize=11)
ax.set(xlim=(-2.2,2.4),ylim=(-2,1.9));ax.set_aspect('equal');ax.axis('off');save(fig,'incline-forces')
fig,ax=plt.subplots(figsize=(6,4.4));a=np.linspace(0,np.pi,80);ax.plot(.45*np.cos(a),1.2+.45*np.sin(a),color='#5c6870',lw=3);ax.plot([-.45,-.45],[1.2,-.6],color='#5c6870',lw=2);ax.plot([.45,.45],[1.2,-.1],color='#5c6870',lw=2)
for x,y,m,w in [(-.45,-.6,'3 kg','30 N'),(.45,-.1,'2 kg','20 N')]:
 ax.add_patch(Rectangle((x-.22,y-.4),.44,.4,facecolor='#e4edf1',edgecolor=blue,lw=2));ax.text(x,y-.2,m,ha='center',fontsize=11);ax.annotate('',xy=(x,y+.6),xytext=(x,y),arrowprops={'arrowstyle':'->','lw':2,'color':blue});ax.text(x+(.35 if x>0 else -.35),y+.35,'T',ha='center');ax.annotate('',xy=(x,y-1.1),xytext=(x,y-.4),arrowprops={'arrowstyle':'->','lw':2,'color':red});ax.text(x+(.45 if x>0 else -.45),y-.8,w,ha='center')
ax.text(-1.65,.3,'Moves down',ha='center');ax.text(1.55,.8,'Moves up',ha='center');ax.set(xlim=(-2.4,2.4),ylim=(-2,2));ax.set_aspect('equal');ax.axis('off');save(fig,'pulley-forces')
