from src.mini_pipeline import run_pipeline

def test_repro():
    r1,_=run_pipeline(42)
    r2,_=run_pipeline(42)
    assert r1==r2
