import utils

def test_clamp():
    assert utils.clamp(5,0,3)==3

def test_slugify_basic():
    assert utils.slugify('Hello World')=='hello-world'

def test_slugify_punct():
    assert utils.slugify('  Rock & Roll!! ')=='rock-roll'

def test_slugify_accents():
    assert utils.slugify('Crème Brûlée')=='creme-brulee'
