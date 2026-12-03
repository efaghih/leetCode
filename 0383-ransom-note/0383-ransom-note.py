class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        
        if len(ransomNote) > len(magazine):
            return False

        myMap = {}
        for i, char in enumerate(magazine):
            myMap[char] = myMap.get(char, 0) + 1
        print(myMap)
        for i, char in enumerate(ransomNote):
            if char not in myMap:
                return False
            elif myMap[char] == 0:
                return False
            else: 
                myMap[char] -= 1
        return True
            
