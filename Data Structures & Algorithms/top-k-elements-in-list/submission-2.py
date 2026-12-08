class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        bucket=[[] for _ in range(len(nums)+1)]
        for i in nums:
            dic[i]=dic.get(i,0)+1
        for num in dic:
            count=dic[num]
            bucket[count].append(num)
        res=[]
        for count in range(len(nums),0,-1):
            for num in bucket[count]:
                res.append(num)
                if len(res)==k:
                    return res
