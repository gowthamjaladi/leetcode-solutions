class Solution:
    def secondHighest(self, s: str) -> int:
        highest = -1
        second_highest = -1
        for ch in s:
            if ch.isdigit():
                digit = int(ch)
                if digit > highest:
                    second_highest = highest
                    highest = digit
                elif digit > second_highest and digit < highest:
                    second_highest = digit
        return second_highest