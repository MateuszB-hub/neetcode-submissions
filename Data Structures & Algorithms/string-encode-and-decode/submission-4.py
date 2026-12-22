class Solution:
    def encode(self, strs: List[str]) -> str:

        result = ""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result


    def decode(self, s: str) -> List[str]:
        # we now have the entire string result to use
        # take it apart and reuse components
        i = 0
        j = s.find("#", i)
        decodedResult = []
        while j!= -1: # while there is still a valid j (meaning that find is real and giving back a "#")
            wordLen = s[i:j]
            wordLen = int(wordLen)
            decodedResult.append(s[j+1:j+1+wordLen])
            i = j+1+wordLen
            j = s.find("#", i)
        return decodedResult