class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxx=0
        for i in accounts:
            maxx=max(maxx,sum(i))
        return maxx

        