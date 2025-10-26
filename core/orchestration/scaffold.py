from pathlib import Path

def scaffold(root: str, names: list[str]) -> None:
    for n in names:
        base = Path(root) / n
        for sub in ["prompts", "scripts", "notebooks", "models", "tests"]:
            (base / sub).mkdir(parents=True, exist_ok=True)
        runpy = base / "scripts" / "run.py"
        if not runpy.exists():
            runpy.write_text("def run(payload):\n    return {'ok': True}\n", encoding="utf-8")
        systxt = base / "prompts" / "system.txt"
        if not systxt.exists():
            family = Path(root).name
            systxt.write_text(f"You are {family}:{n}\nDo only your task.\n", encoding="utf-8")
