class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            mapi = [0]*26
            for c in s:
                mapi[ord(c) - ord('a')] +=1
            res[tuple(mapi)].append(s)
        return list(res.values())
