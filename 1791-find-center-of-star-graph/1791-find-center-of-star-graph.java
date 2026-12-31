class Solution {
    public int findCenter(int[][] edges) {
        int maxFreq = 0;
        int maxKey = 0;
        HashMap<Integer, Integer> frequency = new HashMap<>();
        for(int i = 0; i < edges.length; i++){
            for(int j = 0; j < edges[i].length; j++){
                frequency.put(edges[i][j],frequency.getOrDefault(edges[i][j], 0) + 1);
            }
        }
        for (int key : frequency.keySet()) {
            if (frequency.get(key) > maxFreq) {
                maxFreq = frequency.get(key);
                maxKey = key;
            }
        }
        return maxKey;
    }
}