"""Izruna: latviešu burti -> ro. č->c (pirms e, i) / ci; ņ->ni (pirms i: n); g->gh pirms e, i; j->i, blakus i ar defisi (kuCI-io, a-II)."""
from pron_base import *
C=lambda u,i:('c' if at(u,i+1) in('e','i') and at(u,i+1) else 'ci') if u[i][0]=='č' else None
G=lambda u,i:'gh' if u[i][0]=='g' and at(u,i+1) in('e','i','j') and at(u,i+1) else None
J=lambda u,i:'-i' if u[i][0]=='j' and 'i' in(at(u,i-1),at(u,i+1)) else None
N=lambda u,i:'n' if u[i][0]=='ņ' and at(u,i+1)=='i' else None
pron=make('ro',{'j':'i','ņ':'ni'},[C,G,J,N])
