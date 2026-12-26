class Solution:

    def encode(self, strs: List[str]) -> str:
        e = "#"
        for s in strs:
            e += str(len(s)) + "#" + s + "#"

        return e


    def decode(self, s: str) -> List[str]:
        d : List[str] = []

        if (s == "#"):
            return d

        i = 0
        nextSq = 0
        while i < len(s)-1:
            if s[i] == "#":
                nextSq = i+1
                while s[nextSq] != "#":
                    nextSq +=1
                wLen = int(s[i+1:nextSq])
                word = s[nextSq+1:nextSq+1+wLen]
                d.append(word)
                i = nextSq+wLen
            i +=1
        return d