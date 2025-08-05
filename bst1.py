class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert(data, self.root)

    def _insert(self, data, current_node):
        if data < current_node.data:
            if current_node.left is None:
                current_node.left = Node(data)
            else:
                self._insert(data, current_node.left)
        elif data > current_node.data:
            if current_node.right is None:
                current_node.right = Node(data)
            else:
                self._insert(data, current_node.right)
        else:
            print("Value already exists in the tree.")

    def search(self, data):
         return self._search(data, self.root)

    def _search(self, data, current_node):
        if current_node is None:
            return False
        if data == current_node.data:
            return True
        elif data < current_node.data:
            return self._search(data, current_node.left)
        else:
            return self._search(data, current_node.right)

    def inorder_traversal(self):
        elements = []
        self._inorder_traversal(self.root, elements)
        return elements

    def _inorder_traversal(self, node, elements):
        if node:
            self._inorder_traversal(node.left, elements)
            elements.append(node.data)
            self._inorder_traversal(node.right, elements)


    def level_traversal(self):
        elements=[]
        return self._level_traversal(self.root,elements)



    def _level_traversal(self, node, elements):
        q = []
        size = 0
        if node:
            q.append(node)
            size = size + 1
            while size > 0:
                u = q.pop(0)
                size = size - 1
                print(u.data)
                elements.append(u.data)
                if u.left:
                    q.append(u.left)
                    size = size + 1
                if u.right:
                    q.append(u.right)
                    size = size + 1
        return elements



# Example usage
bst = BST()

bst.insert(50)
bst.insert(30)
bst.insert(20)
bst.insert(40)
bst.insert(70)
bst.insert(60)
bst.insert(80)

print("Inorder traversal:", bst.inorder_traversal())
print("Search for 40:", bst.search(40))
print("Search for 90:", bst.search(90))


res = bst.level_traversal()
print(res)
      
          
