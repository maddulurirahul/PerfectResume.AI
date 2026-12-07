from pathlib import Path

import config


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_required_structure_exists() -> None:
    required_paths = [
        "app.py",
        "config.py",
        "requirements.txt",
        ".env",
        ".env.example",
        ".gitignore",
        "README.md",
        "frontend",
        "backend",
        "modules",
        "tests",
        "assets/styles",
    ]
    for relative_path in required_paths:
        assert (PROJECT_ROOT / relative_path).exists()


def test_configuration_defaults_are_valid() -> None:
    assert config.API_TIMEOUT_SECONDS > 0
    assert config.MAX_UPLOAD_SIZE_MB > 0
    assert config.ALLOWED_RESUME_EXTENSIONS
    assert config.ALLOWED_RESUME_MIME_TYPES
