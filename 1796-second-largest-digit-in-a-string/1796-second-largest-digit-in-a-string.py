class Solution:
    def secondHighest(self, s: str) -> int:
        result = []
        for ch in s:
            if ch.isdigit() and ch not in result:
                result.append(ch)
        finalresult =sorted(result)
        n = len(finalresult)
        if n > 1:
            return int(finalresult[-2])
        else:
            return -1