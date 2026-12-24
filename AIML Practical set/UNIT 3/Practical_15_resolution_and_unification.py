# Experiment 15: Apply Resolution Principle and Unification to prove a theorem in First Order Logic
def unify(a, b, subst=None):
    subst = {} if subst is None else dict(subst)
    if a == b:
        return subst
    if isinstance(a, str) and a.startswith("?"):
        subst[a] = b
        return subst
    if isinstance(b, str) and b.startswith("?"):
        subst[b] = a
        return subst
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0]:
        if len(a) != len(b):
            return None
        for x, y in zip(a[1:], b[1:]):
            subst = unify(x, y, subst)
            if subst is None:
                return None
        return subst
    return None
# P(?x) and not P(abhay) are complementary
print(unify(("P", "?x"), ("P", "abhay")))
{'?x': 'abhay'}
