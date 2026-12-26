class Solution:

    def encode(self, strs: List[str]) -> str:
        e = ""
        for s in strs:
            e += str(len(s)) + "#" + s

        return e


    def decode(self, s: str) -> List[str]:
        res : List[str] = []
        i = 0
        n = len(s)

        while i < n:
            j = i

            while j < n and s[j] != "#":
                j += 1

            length = int(s[i:j])

            start = j + 1
            end = start + length

            res.append(s[start:end])
            i = end
            
        return res