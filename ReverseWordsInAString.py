# Problem: Reverse Words in a String
# LeetCode #151
# Difficulty: Medium
# Approach: Split the string, remove extra spaces, reverse the words, and join them.
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        words = s.split()
        words.reverse()
        return " ".join(words)
