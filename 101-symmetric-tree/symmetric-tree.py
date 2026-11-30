class Solution(object):
    def isSymmetric(self, root):
        if not root:
            return True

        def collect_values(node):
            if not node:
                return [None]
            return [node.val] + collect_values(node.left) + collect_values(node.right)

        def collect_mirrored_values(node):
            if not node:
                return [None]
            return [node.val] + collect_mirrored_values(node.right) + collect_mirrored_values(node.left)

        return collect_values(root.left) == collect_mirrored_values(root.right)