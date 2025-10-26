from pathlib import Path
def test_cb_prompt_exists():
    p = Path('agents/voidfather/circuit_breaker/prompts/system.txt')
    assert p.exists()
