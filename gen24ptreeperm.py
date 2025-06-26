class TreeNode:
    def __init__(self, left=None, right=None, op=None, val= None):
        self.left = left
        self.right = right
        self.op = op  # Operator for internal nodes
        self.val = val
        

def generate_trees_with_n_leaves(n,arr):
    if n == 1:
        return [TreeNode(val=arr[0])]  # A leaf node

    trees = []
    for left_leaves in range(1, n):
        right_leaves = n - left_leaves
        left_subtrees = generate_trees_with_n_leaves(left_leaves,arr[:left_leaves])
        right_subtrees = generate_trees_with_n_leaves(right_leaves,arr[left_leaves:])

        for left in left_subtrees:
            for right in right_subtrees:
                trees.append(TreeNode(left, right))  # No op yet
    return trees


def permutation(arr,n):
    out=[0] * n
    res=[]
    used = [0] * n
    level=0
    doPerm(arr,out,res,used, level,n)
    return res

def doPerm(arr,out,res,used, level,n):
    if level==n:
        res.append(out[:])
        return

    for i in range(n):
        if used[i] == 1:
            continue

        out[level] = arr[i]
        used[i] = 1
        doPerm(arr,out,res,used, level+1,n)
        used[i] = 0

# Assign all combinations of operators to internal nodes
def assign_operators(node, operators):
    if not node.left and not node.right:
        return [node]  # leaf

    assigned_trees = []
    left_variants = assign_operators(node.left, operators)
    right_variants = assign_operators(node.right, operators)

    for left in left_variants:
        for right in right_variants:
            for op in operators:
                new_node = TreeNode(left, right, op)
                assigned_trees.append(new_node)
    return assigned_trees

# Helper to serialize tree
def serialize_tree(root):
    if not root.left and not root.right:
        return root.val
    return f"({serialize_tree(root.left)} {root.op} {serialize_tree(root.right)})"

# Generate all structure trees with 4 leaves
arr = [2,5,8,3]
allarrs=permutation(arr,4)

final_trees = []

for inputarr in allarrs:
    base_trees = generate_trees_with_n_leaves(4,inputarr)
    operators = ['+', '-', '*']

    # Assign all operator combinations
    
    for base in base_trees:
        final_trees.extend(assign_operators(base, operators))

    # Print results
    print(f"Total tree structures with 4 leaves: {len(base_trees)}")
print(f"Total unique trees with ops: {len(final_trees)}\n")

for i, tree in enumerate(final_trees):
    print(f"Tree {i+1}: {serialize_tree(tree)}")
