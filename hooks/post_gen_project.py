"""Generate requirements.txt (and dev) from comma seperated string."""

from pathlib import Path

RUNTIME_DEPS = "{{ cookiecutter.dependencies }}".strip()
DEV_DEPS = "{{ cookiecutter.dev_dependencies }}".strip()


def write_requirements(path: Path, deps: str):
    """Write comma seperated dependencies to requirements files.

    Args:
        path:
            Path to the requirements file.
        deps:
            Comma seperated string of dependencies.
    """
    if deps:
        packages = [d.strip() for d in deps.split(",") if d.strip()]
        path.write_text("\n".join(packages) + "\n")
    else:
        path.write_text("")


write_requirements(Path("requirements.txt"), RUNTIME_DEPS)
write_requirements(Path("requirements-dev.txt"), DEV_DEPS)
