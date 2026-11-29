class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans = []
        def inorder(root,ans):
            if root == None:
                return 
            inorder(root.left,ans)
            ans.append(root.val)
            inorder(root.right,ans)
        
        inorder(root,ans)
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna