class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        longest=0
        cur_num=0
        cur_len=0
        for num in s:
            cur_len=0
            if num-1 not in s:
                cur_len+=1
                cur_num=num
                while cur_num+1 in s:
                    cur_len+=1
                    cur_num+=1
                longest=max(longest, cur_len)
        return longest