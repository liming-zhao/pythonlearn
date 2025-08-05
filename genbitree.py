from itertools import permutations
import copy

class TreeNode:
    def __init__(self, left=None, right=None, value=None):
        self.left = left
        self.right = right
        self.value = value  # Only used for leaves

    def is_leaf(self):
        return self.left is None and self.right is None

    def pretty(self, depth=0):
        indent = "  " * depth
        if self.is_leaf():
            return f"{indent}{self.value}\n"
        left_str = self.left.pretty(depth + 1)
        right_str = self.right.pretty(depth + 1)
        return f"{indent}*\n{left_str}{right_str}"


def generate_structures_with_n_leaves(n):
    if n == 1:
        return [TreeNode()]  # A single leaf with placeholder
    trees = []
    for i in range(1, n):
        left_subtrees = generate_structures_with_n_leaves(i)
        right_subtrees = generate_structures_with_n_leaves(n - i)
        for left in left_subtrees:
            for right in right_subtrees:
                trees.append(TreeNode(left, right))
    return trees


def assign_values_to_leaves(tree, values):
    """Assigns values to the leaves of the tree in left-to-right order."""
    def _assign(node, vals):
        if node.is_leaf():
            node.value = vals.pop(0)
        else:
            _assign(node.left, vals)
            _assign(node.right, vals)

    tree_copy = copy.deepcopy(tree)
    _assign(tree_copy, list(values))
    return tree_copy


# === Main code ===

leaf_values = [1, 2, 3, 4]
structures = generate_structures_with_n_leaves(len(leaf_values))
all_trees = []

for struct in structures:
    for perm in permutations(leaf_values):
        tree_with_values = assign_values_to_leaves(struct, perm)
        all_trees.append(tree_with_values)

# Print the results
print(f"Total trees: {len(all_trees)}\n")
for i, tree in enumerate(all_trees, 1):
    print(f"Tree {i}:\n{tree.pretty()}")