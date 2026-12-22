"""Izruna: latviešu burti -> it."""
from pron_base import *
C=lambda u,i:('c' if at(u,i+1) in('e','i') and at(u,i+1) else 'ci') if u[i][0]=='č' else None
G=lambda u,i:'gh' if u[i][0]=='g' and at(u,i+1) in('e','i','j') and at(u,i+1) else None
S=lambda u,i:'ss' if u[i][0]=='s' and at(u,i-1) and at(u,i-1) in VOW and at(u,i+1) and at(u,i+1) in VOW+'j' else None  # citādi itālis lasa [z]
pron=make('it',{'j':'i','ņ':'gn'},[C,G,S])
