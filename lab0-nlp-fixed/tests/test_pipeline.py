from src.mini_pipeline import run_pipeline

def test_pipeline_runs():
    r,_=run_pipeline()
    assert 'accuracy' in r and 'macro_f1' in r
