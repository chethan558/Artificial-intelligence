
pruned = []

def collect_leaves(node):
    if isinstance(node, int):
        return [node]

    result = []
    for child in node:
        result.extend(collect_leaves(child))
    return result


def alpha_beta(node, alpha, beta, maximizing):

    if isinstance(node, int):
        return node

    if maximizing:
        v = float('-inf')

        for i, child in enumerate(node):
            v = max(v, alpha_beta(child, alpha, beta, False))

            alpha = max(alpha, v)

            if alpha >= beta:
                for remaining in node[i+1:]:
                    pruned.extend(collect_leaves(remaining))
                break

        return v

    else:
        v = float('inf')

        for i, child in enumerate(node):
            v = min(v, alpha_beta(child, alpha, beta, True))

            beta = min(beta, v)

            if beta <= alpha:
                for remaining in node[i+1:]:
                    pruned.extend(collect_leaves(remaining))
                break

        return v


tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

result = alpha_beta(tree, float('-inf'), float('inf'), True)

print("Alpha-Beta Pruning")
print("------------------")
print("Final value of MAX node:", result)
print("Pruned nodes:", pruned)
print("Optimal value:", result)