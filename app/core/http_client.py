import asyncio
import httpx
from typing import Optional
from .config import HTTP_TIMEOUT, HTTP_RETRIES

async def fetch_with_retry(url: str, params: Optional[dict] = None, headers: Optional[dict] = None) -> httpx.Response:
    """
    Perform an async GET with retry.
    Retries up to HTTP_RETRIES if request fails due to network/server issues.
    """
    
    last_exception = None
    
    for attempt in range(HTTP_RETRIES + 1):
        try:
            async with httpx.AsyncClient(timeout=HTTP_TIMEOUT) as client:
                response = await client.get(url, params=params, headers=headers)
                response.raise_for_status()
                return response
        
        except (httpx.HTTPError, httpx.RequestError) as exc:
            last_exception = exc
            
            # Retry if attempts are left
            if attempt < HTTP_RETRIES:
                await asyncio.sleep(0.2)  # small backoff
                continue
            
            raise  # Out of retries → raise last error
    
    # Should never reach here
    raise last_exception
