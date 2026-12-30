class Solution {
    public String kthDistinct(String[] arr, int k) {
        HashMap<String, Integer> distinct = new HashMap<>();
        for(int i = 0; i < arr.length; i++){
            distinct.put(arr[i], distinct.getOrDefault(arr[i], 0)+ 1);
        }
        for (int i = 0; i < arr.length; i++) {
            if (distinct.get(arr[i]) == 1) {
                k--;
                if (k == 0) {
                    return arr[i];
                }
            }
        }
        return "";
    }
}