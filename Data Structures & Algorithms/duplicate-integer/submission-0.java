
class Solution {
    public boolean hasDuplicate(int[] nums) {
        int n = nums.length;
        Set<Integer> s = Arrays.stream(nums).boxed().collect(Collectors.toSet());;
        return n!= s.size();
    }
}
