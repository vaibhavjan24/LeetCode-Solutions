class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        myDict=dict()
        for i in range(len(nums)):
            if (nums[i] in myDict)==True:
                myDict[nums[i]]=myDict[nums[i]]+1
            else:
                myDict[nums[i]]=1
        return max(myDict, key=myDict.get)