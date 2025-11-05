from typing import List

def find_pairs(nums: List[int], k: int) -> List[tuple]:
    """
    Returns all unique pairs that sum up to k.
    Example: nums=[1,2,3,4], k=5 -> [(1,4), (2,3)]
    """
    seen = set()
    pairs = set()

    for num in nums:
        target = k - num
        if target in seen:
            pairs.add(tuple(sorted((num, target))))
        seen.add(num)

    return list(pairs)
