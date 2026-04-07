from src.mini_pipeline import run_pipeline

def test_no_leakage():
    _,vec=run_pipeline()
    assert 'khongtontaitrain' not in vec.vocabulary_
