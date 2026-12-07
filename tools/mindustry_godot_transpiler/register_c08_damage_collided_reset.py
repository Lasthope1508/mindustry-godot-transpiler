"""N3015 Collided.reset registration; cohesive actual set/reset receiver slice.

The reset-specific source binding is validated independently by its test/proof.
Shared source fields and implicit allocation earn zero additional method credit.
"""
from register_c08_damage_collided_set import main, method_symbol


if __name__=='__main__':
    assert method_symbol('reset')['source_method_credit']==1
    main()
