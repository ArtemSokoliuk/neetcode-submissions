class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ind_start = 0
        ind_end = len(numbers)-1
        while ind_start < ind_end:
            curr_cum = numbers[ind_start]+numbers[ind_end]
            if curr_cum == target:
                return [ind_start+1, ind_end+1]
            elif curr_cum < target:
                ind_start+=1
            elif curr_cum > target:
                ind_end-=1
        