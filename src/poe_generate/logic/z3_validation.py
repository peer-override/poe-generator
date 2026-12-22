from .model import Status


def solve_with_z3(facts, rules, query):
    try:
        import z3
    except ImportError as error:
        raise RuntimeError("Z3 validation requires the z3-solver package") from error
    facts = set(facts)
    atoms = facts | {query, query.opposite()}
    for rule in rules:
        atoms.add(rule.consequent)
        atoms.update(rule.antecedents)
    atoms = sorted(atoms)
    solver = z3.Solver()
    states = [{atom: z3.Bool(f"step_{step}_{index}") for index, atom in enumerate(atoms)} for step in range(len(atoms) + 1)]
    for atom in atoms:
        solver.add(states[0][atom] == z3.BoolVal(atom in facts))
    for step in range(len(atoms)):
        for atom in atoms:
            derivations = [z3.And(*(states[step][premise] for premise in rule.antecedents)) for rule in rules if rule.consequent == atom]
            solver.add(states[step + 1][atom] == z3.Or(states[step][atom], *derivations))
    if solver.check() != z3.sat:
        raise RuntimeError("Z3 could not solve the bounded closure encoding")
    model = solver.model()
    positive = z3.is_true(model.eval(states[-1][query], model_completion=True))
    negative = z3.is_true(model.eval(states[-1][query.opposite()], model_completion=True))
    if positive and negative:
        return Status.CONFLICT
    if positive:
        return Status.ENTAILED
    if negative:
        return Status.CONTRADICTED
    return Status.UNKNOWN
