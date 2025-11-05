from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import List, Optional, Annotated
from app.services.pair_logic import find_pairs

router = APIRouter()

# ✅ Request schema
class PairRequest(BaseModel):
    # Use Annotated + Field so static type checkers don't see a call expression
    nums: List[int] = Field(..., min_items=1, description="List of integers (at least 1)")
    k: int = Field(..., ge=0, description="Target value (>=0)")

# ✅ Response schema
class PairResponse(BaseModel):
    indices: Optional[List[int]] = Field(None, description="Indices of the pair found")
    values: Optional[List[int]] = Field(None, description="Values of the pair found")

@router.post("/api/price-gap-pair", response_model=Optional[PairResponse])
async def price_gap_pair(body: PairRequest):
    """
    nums[j] - nums[i] >= k, with lexicographically smallest pair.
    """
    nums = body.nums
    k = body.k
    # Validate input
    if not isinstance(nums, list) or not nums or not all(isinstance(x, int) for x in nums):
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Invalid input: nums must be a non-empty list of integers.")
    if not isinstance(k, int) or k < 0:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Invalid input: k must be an integer >= 0.")
    # build list of index pairs (i, j) with i < j and nums[j] - nums[i] >= k
    pairs = [(i, j) for i in range(len(nums)) for j in range(i + 1, len(nums)) if nums[j] - nums[i] >= k]
    if not pairs:
        return None
    # choose lexicographically smallest pair of indices
    i, j = min(pairs)
    return PairResponse(indices=[i, j], values=[nums[i], nums[j]])
@router.post("/pair")
async def pair_exists(body: PairRequest):
    """Compatibility endpoint used by tests: returns whether any pair summing to k exists."""
    pairs = find_pairs(body.nums, body.k)
    if pairs:
        # Return all pairs for clarity
        return {"pair_exists": True, "pairs": pairs}
    return {"pair_exists": False, "pairs": []}
    return {"pair_exists": False, "pairs": []}
    return {"pair_exists": bool(pairs)}
