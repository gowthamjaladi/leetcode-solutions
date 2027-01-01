class Solution {
    public List<Integer> majorityElement(int[] nums) {
        int element1 = 0;
        int element2 = 0; 
        int count1 = 0;
        int count2 = 0;
        for(int i = 0; i < nums.length; i++){
            if(count1 == 0 && element2 != nums[i]){
                element1 = nums[i];
                count1 = count1 + 1;
            }
            else if(count2 == 0 && element1 != nums[i]){
                element2 = nums[i];
                count2 = count2 + 1;
            }
            else if(element1 == nums[i]){
                count1 = count1 + 1;
            }
            else if(element2 == nums[i]){
                count2 = count2 + 1;
            }
            else{
                count1 = count1 - 1;
                count2 = count2 - 1;
            }
        }
        ArrayList<Integer> result = new ArrayList<>();
        int finalCount1 = 0;
        int finalCount2 = 0;
        for(int i = 0; i < nums.length; i++){
            if(element1 == nums[i]){
                finalCount1 = finalCount1 + 1;
            }
            else if(element2 == nums[i]){
                finalCount2 = finalCount2 + 1;
            }
        }
        if(finalCount1 > nums.length / 3){
            result.add(element1);
        }
        if(finalCount2 > nums.length / 3){
            result.add(element2);
        }
        return result;
    }
}