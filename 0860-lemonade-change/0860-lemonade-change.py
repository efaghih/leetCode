class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        
        ex5 = 0      #exchange
        ex10 = 0      #exchange
        for b in bills:
            print(ex5,ex10)
            if b == 20:
                if (ex10 - 10 >= 0) and (ex5 - 5 >= 0):
                    ex10 -= 10
                    ex5 -= 5
                elif ex5 - 15 >= 0:
                    ex5 -= 15
                else:
                    return False
            
            if b == 10:
                if (ex5-5) >= 0:
                    ex5 -= 5
                    ex10 += 10
                else:
                    return False
            
            if b == 5:
                ex5 += 5


        return True

            
        return True