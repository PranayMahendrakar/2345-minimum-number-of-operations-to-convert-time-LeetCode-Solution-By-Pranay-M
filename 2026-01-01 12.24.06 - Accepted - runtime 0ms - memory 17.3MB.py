class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        def toMinutes(time):
            h, m = map(int, time.split(':'))
            return h * 60 + m
        
        diff = toMinutes(correct) - toMinutes(current)
        ops = 0
        for inc in [60, 15, 5, 1]:
            ops += diff // inc
            diff %= inc
        return ops