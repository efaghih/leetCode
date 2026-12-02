class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        i = 1
        answer = []
        while i < n+1:

            if i % 15 == 0:
                answer.append("FizzBuzz")
            elif i % 5 == 0:
                answer.append("Buzz")
            elif i % 3 == 0:
                answer.append("Fizz")
            else:
                answer.append(str(i))
            i += 1
        return answer