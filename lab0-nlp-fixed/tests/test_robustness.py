from src.utils import preprocess

def test_empty(): assert preprocess([""])[0]==""  
def test_space(): assert preprocess(["   "])[0]==""  
def test_long(): assert isinstance(preprocess(["a "*10000])[0],str)  
def test_emoji(): assert "😊" in preprocess(["😊"])[0]  
def test_teencode(): assert isinstance(preprocess(["ko biet gi"])[0],str)
