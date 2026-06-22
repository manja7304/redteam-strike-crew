from src.agents.runner import run_agent

def test_crew():
    out = run_agent('assess demo-target.local')
    assert len(out['trace']) == 4
