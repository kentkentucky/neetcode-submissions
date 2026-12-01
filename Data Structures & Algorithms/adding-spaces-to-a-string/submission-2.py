class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        pass
        # get the length of spaces
        n = len(spaces)
        # create parts
        parts = [None] * n
        # keep track of index
        k = 0

        # loop through spaces
        for i in range(n):
            parts[i] = s[k:spaces[i]]
            # update k
            k = spaces[i]

        # return final string
        return " ".join(parts) + " " + s[k:]