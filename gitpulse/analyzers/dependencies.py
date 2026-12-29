from ..core import Finding, iter_files, read_text


def analyze(root):
    findings = []
    for path in iter_files(root, "requirements*.txt"):
        for number, line in enumerate(read_text(path).splitlines(), 1):
            spec = line.split("#")[0].strip()
            if spec and not spec.startswith("-") and "==" not in spec and " @ " not in spec:
                findings.append(Finding(
                    "dependencies", "medium", path.relative_to(root).as_posix(), number,
                    f"'{spec}' is not pinned to an exact version.",
                ))
    return findings
