"""Every analyzer is a function: analyze(root: Path) -> list[Finding]."""
from . import dependencies, duplicates, unused

ANALYZERS = [duplicates.analyze, unused.analyze, dependencies.analyze]
