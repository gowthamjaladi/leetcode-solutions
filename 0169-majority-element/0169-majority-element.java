class Solution {
    public int majorityElement(int[] nums) {
        int element = 0;
        int count = 0;
        for(int i = 0; i < nums.length; i++){
            if(count == 0){
                element = nums[i];
                count = count + 1;
            }
            else if(element == nums[i]){
                count = count + 1; 
            }
            else if(element != nums[i]){
                count = count - 1;
            }
        }
        int newCount = 0;
        for(int i = 0; i < nums.length; i++){
            if(element == nums[i]){
                newCount = newCount + 1;
            }
        }
        if(newCount > nums.length / 2){
            return element;
        }
        return -1;
    }
}