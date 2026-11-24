DBL={'win','get','run','put','sit'}
def ing(v):
    if v=='be': return 'being'
    if v in DBL: return v+v[-1]+'ing'
    if v.endswith('ee'): return v+'ing'
    if v.endswith('e'): return v[:-1]+'ing'
    return v+'ing'
def sform(v):
    if v=='be': return 'is'
    if v=='have': return 'has'
    if v.endswith(('s','x','ch','sh')): return v+'es'
    if v.endswith('y') and v[-2] not in 'aeiou': return v[:-1]+'ies'
    return v+'s'
def ingp(p): a=p.split(' ',1); return ing(a[0])+(' '+a[1] if len(a)>1 else '')
def sp(p): a=p.split(' ',1); return sform(a[0])+(' '+a[1] if len(a)>1 else '')
