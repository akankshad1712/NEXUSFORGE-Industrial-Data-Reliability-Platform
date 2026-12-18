from nexusforge.domain.contracts import check_backward_compatibility


def test_additive_field_is_backward_compatible():
    assert check_backward_compatibility({"id", "value"}, {"id", "value", "unit"})

def test_removing_required_field_is_not_backward_compatible():
    assert not check_backward_compatibility({"id", "value"}, {"id"})
