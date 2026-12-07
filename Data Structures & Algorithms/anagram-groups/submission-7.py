class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic =defaultdict(list)
        for s in strs:
            s2=''.join(sorted(s))
            if s2 in dic:
                dic[s2].append(s)
            else:
                dic[s2]=[s]
        res=[]
        for key in dic:
            res.append(dic[key])
        return res
