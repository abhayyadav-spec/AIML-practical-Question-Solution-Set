# Experiment 16: Represent knowledge using a Semantic Network and infer new facts using Forward Chaining
facts = {
    ("is_a", "sparrow", "bird"),
    ("has_property", "bird", "wings"),
    ("is_a", "bird", "animal")
}
rules = [
    (("is_a", "?x", "bird"), ("can", "?x", "fly")),
    (("is_a", "?x", "bird"), ("has_property", "?x", "wings"))
]
def forward_chain(facts, rules):
    changed = True
    while changed:
        changed = False
        for premise, conclusion in rules:
            if premise[0] == "is_a" and premise[1] == "?x":
                for fact in list(facts):
                    if fact[0] == premise[0] and fact[2] == premise[2]:
                        new_fact = tuple(conclusion[0] if v == conclusion[0]
                                         else fact[1] if v == "?x" else v
                                         for v in conclusion)
                        if new_fact not in facts:
                            facts.add(new_fact)
                            changed = True
    return facts
for f in sorted(forward_chain(facts, rules)):
    print(f)
('can', 'sparrow', 'fly')
('has_property', 'sparrow', 'wings')
...
