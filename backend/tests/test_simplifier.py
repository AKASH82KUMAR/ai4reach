from simplifier import Simplifier
def test_basic():
    s = Simplifier()
    out = s.simplify('Administer antipyretic if fever exceeds 38.5C for 2 days.')
    assert 'fever medicine' in out.lower()
if __name__ == '__main__':
    test_basic()
    print('ok')
