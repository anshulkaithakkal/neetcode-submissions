class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}

        for i in strs:
            sort = sorted(i)
            fingerprint = "".join(sort)

            if fingerprint not in d:
                d[fingerprint] = []

            
            d[fingerprint].append(i)
        
        return list(d.values())