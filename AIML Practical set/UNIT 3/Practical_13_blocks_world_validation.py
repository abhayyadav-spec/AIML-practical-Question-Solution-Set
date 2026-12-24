# Experiment 13: Represent the classic AI Blocks World Problem and check stacking states
def valid_state(blocks, on, on_table):
    if len(set(on.values())) != len(on):
        return False, "A block has more than one block on it"
    if set(on) & set(on_table):
        return False, "A block cannot be both on another block and on table"
    if any(x not in blocks or y not in blocks for x, y in on.items()):
        return False, "Unknown block"
    if any(x == y for x, y in on.items()):
        return False, "A block cannot be on itself"
    # Detect cycles in the on relation
    for start in blocks:
        seen = set()
        cur = start
        while cur in on:
            if cur in seen:
                return False, "Cycle detected"
            seen.add(cur)
            cur = on[cur]
    return True, "Valid state"
blocks = {"A", "B", "C"}
on = {"B": "A", "C": "B"}
on_table = {"A"}
print(valid_state(blocks, on, on_table))
(True, 'Valid state')
