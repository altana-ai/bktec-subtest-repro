# Permutation 1: All subtests pass
def test_all_subtests_pass(subtests):
    with subtests.test(msg="check A"):
        assert True
    with subtests.test(msg="check B"):
        assert True
    with subtests.test(msg="check C"):
        assert True


# Permutation 2: First subtest fails, rest pass
def test_first_fails_rest_pass(subtests):
    with subtests.test(msg="failing first"):
        assert False, "first subtest fails"
    with subtests.test(msg="passing second"):
        assert True
    with subtests.test(msg="passing third"):
        assert True


# Permutation 3: Last subtest fails, rest pass
def test_last_fails_rest_pass(subtests):
    with subtests.test(msg="passing first"):
        assert True
    with subtests.test(msg="passing second"):
        assert True
    with subtests.test(msg="failing last"):
        assert False, "last subtest fails"


# Permutation 4: Middle subtest fails
def test_middle_fails(subtests):
    with subtests.test(msg="passing first"):
        assert True
    with subtests.test(msg="failing middle"):
        assert False, "middle subtest fails"
    with subtests.test(msg="passing last"):
        assert True


# Permutation 5: ALL subtests fail
def test_all_subtests_fail(subtests):
    with subtests.test(msg="fail A"):
        assert False, "A fails"
    with subtests.test(msg="fail B"):
        assert False, "B fails"
    with subtests.test(msg="fail C"):
        assert False, "C fails"


# Permutation 6: Single subtest passes
def test_single_subtest_passes(subtests):
    with subtests.test(msg="only one"):
        assert True


# Permutation 7: Single subtest fails
def test_single_subtest_fails(subtests):
    with subtests.test(msg="only one"):
        assert False, "single subtest fails"


# Permutation 8: Mixed with code OUTSIDE subtests that passes
def test_code_outside_subtests_passes(subtests):
    x = 1 + 1
    assert x == 2  # code outside subtests
    with subtests.test(msg="subtest A"):
        assert True
    with subtests.test(msg="subtest B fails"):
        assert False, "B fails"
    with subtests.test(msg="subtest C"):
        assert True


# Permutation 9: Code outside subtests FAILS
def test_code_outside_subtests_fails(subtests):
    with subtests.test(msg="subtest passes"):
        assert True
    assert False, "code outside subtests fails"


# Permutation 10: No subtests at all (baseline)
def test_no_subtests_passes():
    assert True


def test_no_subtests_fails():
    assert False, "plain test fails"


# Permutation 11: Subtests with kwargs (not msg)
def test_subtests_with_kwargs(subtests):
    for val in [1, 2, 3]:
        with subtests.test(val=val):
            assert val > 0
    with subtests.test(val=0):
        assert 0 > 0  # fails


# Permutation 12: Subtests with both msg and kwargs
def test_subtests_msg_and_kwargs(subtests):
    with subtests.test(msg="positive", val=5):
        assert 5 > 0
    with subtests.test(msg="negative", val=-1):
        assert -1 > 0  # fails


# Permutation 13: Many subtests (10+) with one failure
def test_many_subtests_one_failure(subtests):
    for i in range(10):
        with subtests.test(msg=f"iteration {i}"):
            if i == 7:
                assert False, f"iteration {i} fails"
            else:
                assert True


# Permutation 14: Subtest with no msg or kwargs
def test_subtest_no_msg(subtests):
    with subtests.test():
        assert True
    with subtests.test():
        assert False, "unnamed subtest fails"
