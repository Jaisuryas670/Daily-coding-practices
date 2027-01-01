class Solution(object):
    def maximumWealth(self, accounts):
        maximum=0
        for i in accounts:
            total=sum(i)
            if(maximum<total):
                maximum=total
        return maximum

        