"""Izruna: latviešu burti -> sr. ai/ei/oi/mui -> aj/ej/oj/muj (srpsko i iza samoglasnika čita se kao poseban slog)."""
from pron_base import *
def _j(u,i):
    # i iza samoglasnika u istom slogu (ista veličina slova) -> j; paIS (hijat) ostaje i
    if u[i][0]=='i' and at(u,i-1) in ('a','e','o') and u[i-1][1]==u[i][1]: return 'j'
    if u[i][0]=='i' and at(u,i-1)=='u' and i==len(u)-1 and u[i-1][1]==u[i][1]: return 'j'
pron=make('sr',{'ņ':'nj'},[_j])
