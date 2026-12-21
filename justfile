default:
    @just --list

# Enable this repository's git hooks (run once per clone)
setup:
    git config core.hooksPath .githooks

test-hooks:
    PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts
