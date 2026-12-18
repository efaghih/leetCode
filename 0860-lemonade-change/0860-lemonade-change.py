class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        fives = []
        tens = []

        for b in bills:
            if b == 5:
                fives.append(b)
            elif b == 10:
                tens.append(b)


            if b == 20:
                if (len(tens) < 1 and len(fives) < 3) or (len(tens)>=1 and len(fives) < 1):
                    return False
                else:
                    if len(tens) >= 1 and len(fives) >= 1:
                        tens.pop()
                        fives.pop()
                    else: 
                        fives.pop()
                        fives.pop()
                        fives.pop()
            if b == 10:
                if len(fives) < 1:
                    return False
                else:
                    fives.pop()
            
        return True