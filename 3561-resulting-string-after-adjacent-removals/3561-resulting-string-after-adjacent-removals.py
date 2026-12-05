class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        top = -5
        for c in map(ord, s):
            d = c - top
            if d == 1 or d == -1 or d == 25 or d == -25:
                st.pop()
                top = st[-1] if st else -5
            else:
                st.append(c)
                top = c
        return ''.join(map(chr, st))