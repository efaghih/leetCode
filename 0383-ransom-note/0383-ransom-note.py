class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        
        if len(ransomNote) > len(magazine):
            return False

        myMap = {}
        for char in magazine:
            myMap[char] = myMap.get(char, 0) + 1
        
        for i, char in enumerate(ransomNote):
            if char not in myMap or myMap[char] == 0:
                return False
            else: 
                myMap[char] -= 1
        return True