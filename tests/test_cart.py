"""Sanity tests for cart module.

The intentional bug in service_x.cart.get_cart_item is NOT covered here -
that's what Zentinel's patch agent should add a regression test for.
"""

from service_x import cart


def test_load_carts_returns_dict():
    assert isinstance(cart._load_carts(), dict)
