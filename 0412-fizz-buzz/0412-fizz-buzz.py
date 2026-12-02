class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        divCheck = {3:'Fizz', 5:'Buzz'}

        ans = []
        
        for i in range (1, n+1):
            tmp = []
            for key in divCheck:
                if i % key == 0:
                    tmp.append(divCheck[key])

            if not tmp:
                tmp.append(str(i))

            ans.append(''.join(tmp))

        return ans       
