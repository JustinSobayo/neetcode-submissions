class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        understanding:
        for this question, we are givcen an array of strings and they want us to group the anagrams into sublists and i can output in any order
        for example
        strs = ["act","pots","tops","cat","stop","hat"]
        {1 a 1 c 1 t : [act, cat]}

        """
        char_freq = defaultdict(list)
        for word in strs:
            freq = [0] * 26
            for char in word:
                num = ord(char) - ord('a')
                freq[num] += 1
            char_freq[tuple(freq)].append(word)
        return list(char_freq.values())