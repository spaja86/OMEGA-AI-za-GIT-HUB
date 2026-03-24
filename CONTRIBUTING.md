# Contributing to OMEGA AI

Thank you for your interest in contributing!

## Getting Started

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make your changes and add tests
4. Run the test suite (`pytest`)
5. Commit your changes (`git commit -m 'feat: describe change'`)
6. Push to your fork (`git push origin feature/my-feature`)
7. Open a Pull Request

## Code Style

- Format code with **black** (`black omega_ai tests`)
- Lint with **flake8** (`flake8 omega_ai tests --max-line-length=100`)
- Type-check with **mypy** (`mypy omega_ai`)

## Testing

All new features should include unit tests in the `tests/` directory.

```bash
pytest --cov=omega_ai
```

## Reporting Issues

Please use [GitHub Issues](https://github.com/spaja86/OMEGA-AI-za-GIT-HUB/issues) to report bugs
or request features.

## Code of Conduct

Be respectful, inclusive, and constructive in all interactions.
