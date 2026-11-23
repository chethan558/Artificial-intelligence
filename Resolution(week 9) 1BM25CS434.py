KB = [
    "For all x, Food(x) -> Likes(John, x)",
    "Food(Apple) and Food(Vegetables)",
    "For all x,y, (Eats(x,y) and NotKilled(x)) -> Food(y)",
    "Eats(Anil, Peanuts)",
    "Alive(Anil)",
    "For all x, Eats(Anil,x) -> Eats(Harry,x)",
    "For all x, NotKilled(x) -> Alive(x)",
    "For all x, Alive(x) -> NotKilled(x)"
]

query = "Likes(John, Peanuts)"

print("KNOWLEDGE BASE:")
for statement in KB:
    print(statement)

print("\nQUERY:", query)



clauses = [
    [(False, "Food", ("?x",)),
     (True, "Likes", ("John", "?x"))],

    [(True, "Food", ("Apple",))],

    [(True, "Food", ("Vegetables",))],

    [(False, "Eats", ("?x", "?y")),
     (True, "Killed", ("?x",)),
     (True, "Food", ("?y",))],

    [(True, "Eats", ("Anil", "Peanuts"))],

    [(True, "Alive", ("Anil",))],

    [(False, "Eats", ("Anil", "?w")),
     (True, "Eats", ("Harry", "?w"))],

    [(True, "Killed", ("?g",)),
     (True, "Alive", ("?g",))],

    [(False, "Alive", ("?k",)),
     (False, "Killed", ("?k",))]
]

print("\nCNF CLAUSES:")
for i, clause in enumerate(clauses, 1):
    print("C", i, "=", clause)



negated_query = [
    (False, "Likes", ("John", "Peanuts"))
]
clauses.append(negated_query)

print("\nNEGATED QUERY ADDED:")
print(negated_query)


def substitute(term, subst):
    while term in subst:
        term = subst[term]
    return term


def unify(x, y, subst=None):

    if subst is None:
        subst = {}

    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return subst

    if isinstance(x, str) and x.startswith("?"):
        subst[x] = y
        return subst

    if isinstance(y, str) and y.startswith("?"):
        subst[y] = x
        return subst

    return None


def resolve(clause1, clause2):

    for lit1 in clause1:

        for lit2 in clause2:

            if (lit1[0] != lit2[0] and
                lit1[1] == lit2[1]):

                subst = unify(
                    lit1[2][0],
                    lit2[2][0],
                    {}
                )

                if subst is not None:

                    valid = True

                    for a, b in zip(lit1[2], lit2[2]):

                        subst = unify(a, b, subst)

                        if subst is None:
                            valid = False
                            break

                    if valid:

                        new_clause = []

                        for lit in clause1:
                            if lit != lit1:
                                args = tuple(
                                    substitute(x, subst)
                                    for x in lit[2]
                                )
                                new_clause.append(
                                    (lit[0], lit[1], args)
                                )

                        for lit in clause2:
                            if lit != lit2:
                                args = tuple(
                                    substitute(x, subst)
                                    for x in lit[2]
                                )
                                new_clause.append(
                                    (lit[0], lit[1], args)
                                )

                        return new_clause, subst

    return None, None


print("\nRESOLUTION PROOF:")

c1 = clauses[0]
c2 = clauses[9]

r1, s1 = resolve(c1, c2)

print("\nStep 1:")
print("Unifier:", s1)
print("Resolvent:", r1)



c3 = clauses[3]
c4 = clauses[4]

r2, s2 = resolve(c3, c4)

print("\nStep 2:")
print("Unifier:", s2)
print("Resolvent:", r2)



r3, s3 = resolve(r1, r2)

print("\nStep 3:")
print("Unifier:", s3)
print("Resolvent:", r3)


c5 = clauses[8]
c6 = clauses[5]

r4, s4 = resolve(c5, c6)

print("\nStep 4:")
print("Unifier:", s4)
print("Resolvent:", r4)



empty_clause, s5 = resolve(r3, r4)

print("\nStep 5:")
print("Unifier:", s5)
print("Resolvent:", empty_clause)


if empty_clause == []:
    print("\nEmpty clause generated: {}")
    print("QUERY IS PROVED")
else:
    print("\nQUERY CANNOT BE PROVED")