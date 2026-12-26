# Contributing to Quote of the Day

## Project Status

This is a **personal project** actively maintained by a single developer ([@PerryLink](https://github.com/PerryLink)). External contributions are welcome but may not always be merged — the primary goal is to keep the tool simple and focused.

---

## Reporting Issues

Found a bug or have a feature request? Please [open an issue](https://github.com/PerryLink/quote-of-the-day/issues) and include:

- **Bug reports**: Python version, OS, full error output, and steps to reproduce
- **Feature requests**: Use case and expected behavior

---

## Development Setup

**Prerequisites:** Python 3.10+, [Poetry](https://python-poetry.org/)

```bash
# 1. Fork and clone the repository
git clone https://github.com/PerryLink/quote-of-the-day.git
cd quote-of-the-day

# 2. Install dependencies (including dev)
poetry install

# 3. Run the tests
poetry run pytest

# 4. Run the tool locally
poetry run quote-of-the-day
```

---

## Code Style

This project follows **[PEP 8](https://peps.python.org/pep-0008/)**.

Key conventions:
- 4-space indentation
- Maximum line length: 88 characters
- Descriptive variable names; avoid single-letter names outside loop counters
- Keep functions small and focused on a single responsibility

---

## Submitting a Pull Request

1. **Fork** the repository and create a branch from `main`:
   ```bash
   git checkout -b fix/your-description
   ```

2. **Make your changes** and ensure all tests pass:
   ```bash
   poetry run pytest
   ```

3. **Commit** with a clear message:
   ```bash
   git commit -m "fix: brief description of what was fixed"
   ```

4. **Push** to your fork and **open a Pull Request** against the `main` branch.

5. In the PR description, explain:
   - What problem it solves
   - How to test the change

---

## Contact

Maintainer: PerryLink — novelnexusai@outlook.com
