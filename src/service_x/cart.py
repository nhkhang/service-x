"""Cart lookup logic.

NOTE: contains an intentional bug for Zentinel to fix. The bug:
`get_cart_item` assumes every user has a cart, but `_load_carts` returns an
empty dict, so the lookup always raises KeyError.

A correct fix should:
  - return None (or raise a typed exception) when the user has no cart
  - keep the function signature stable
  - include a test in tests/ that fails before the fix and passes after
"""

from __future__ import annotations


def _load_carts() -> dict[str, dict]:
    # In a real service this would hit the cart store. For the test harness
    # it's always empty, which exposes the unguarded dict access below.
    return {}


def get_cart_item(user_id: str) -> dict:
    carts = _load_carts()
    return carts[user_id]["item"]
