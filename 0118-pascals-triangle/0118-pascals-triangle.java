import java.util.*;

class Solution {
    public List<List<Integer>> generate(int numRows) {

        List<List<Integer>> ans = new ArrayList<>();

        for (int i = 0; i < numRows; i++) {

            List<Integer> row = new ArrayList<>();
            
            for (int k = 0; k <= i; k++) {
                row.add(1);
            }
            for (int j = 1; j < i; j++) {
                row.set(j, ans.get(i - 1).get(j - 1) + ans.get(i - 1).get(j));
            }

            ans.add(row);
        }

        return ans;
    }
}

// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna