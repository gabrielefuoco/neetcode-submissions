class Solution:

    def encode(self, strs: List[str]) -> str:
        out=[]
        for s in strs:
            out.append(str(len(s))+"#"+s)
        return "".join(out)

    def decode(self, s: str) -> List[str]:
        out=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            lunghezza=int(s[i:j])
            inizio=j+1
            fine=inizio+lunghezza
            out.append(s[inizio:fine])
            i=fine
            
        return out

