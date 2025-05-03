"""
Boyer-Moore algorithm for Chinese text search
Aligned with Java version's BoyerMooreChinese
"""
from typing import List

class BoyerMooreChinese:
    """Boyer-Moore algorithm for Chinese text search"""
    
    def __init__(self, pattern: str):
        """
        Initialize the algorithm with a pattern
        
        Args:
            pattern: Pattern to search for
        """
        self.pattern = pattern
        self.R = 65536  # Unicode character set size
        
        # Bad character rule array
        self.right = [-1] * self.R
        for i in range(len(pattern)):
            self.right[ord(pattern[i])] = i
        
        # Good suffix rule arrays
        self.suffix = [-1] * len(pattern)
        self.prefix = [False] * len(pattern)
        self._compute_suffix(pattern, self.suffix, self.prefix)
    
    def _compute_suffix(self, pattern: str, suffix: List[int], prefix: List[bool]):
        """
        Compute good suffix rule arrays
        
        Args:
            pattern: Pattern to search for
            suffix: Suffix array
            prefix: Prefix array
        """
        m = len(pattern)
        for i in range(m - 1):
            j = i
            k = 0
            while j >= 0 and pattern[j] == pattern[m - 1 - k]:
                j -= 1
                k += 1
                suffix[k] = j + 1
            if j == -1:
                prefix[k] = True
    
    def search_all(self, text: str) -> List[int]:
        """
        Find all occurrences of the pattern in the text
        
        Args:
            text: Text to search in
            
        Returns:
            List of positions where the pattern occurs
        """
        positions = []
        m = len(self.pattern)
        n = len(text)
        i = 0
        
        while i <= n - m:
            j = m - 1
            while j >= 0 and self.pattern[j] == text[i + j]:
                j -= 1
            
            if j < 0:
                positions.append(i)
                i += (m - self.suffix[0]) if i + m < n else 1
            else:
                i += max(1, j - self.right[ord(text[i + j])])
        
        return positions
