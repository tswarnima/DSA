class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # Priority 1: Place a bucket to the right (i + 1)
                # This can potentially feed another hamster at i + 2
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Skip i + 1 (the bucket) and i + 2 (already fed by this bucket)
                    i += 3
                # Priority 2: Place a bucket to the left (i - 1) if right is unavailable
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # Impossible to feed this hamster
                else:
                    return -1
            else:
                i += 1
                
        return buckets