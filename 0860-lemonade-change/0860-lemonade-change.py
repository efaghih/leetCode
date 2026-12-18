class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        #cleaner version of the commented approach below:
        #if/elif/else pattern is important!

        fives = 0
        tens = 0

        for b in bills:
            if b == 5:
                fives += 5

            elif b == 10:
                if fives == 0:
                    return False
            
                fives -= 5
                tens += 10

            else :
                if tens >= 10 and fives >= 5:
                    tens -= 10
                    fives -= 5
                elif tens == 0 and fives >= 15:
                    fives -= 15
                
                else: return False
            
        return True




        #ex5 = 0      #exchange
        #ex10 = 0      #exchange
        #for b in bills:
        #    
        #    if b == 20:
        #        if (ex10 - 10 >= 0) and (ex5 - 5 >= 0):
        #            ex10 -= 10
        #            ex5 -= 5
        #        elif ex5 - 15 >= 0:
        #            ex5 -= 15
        #        else:
        #            return False
        #    
        #    if b == 10:
        #        if (ex5-5) >= 0:
        #            ex5 -= 5
        #            ex10 += 10
        #        else:
        #            return False
        #    
        #    if b == 5:
        #        ex5 += 5
#
#
        #return True
#
            
        return True