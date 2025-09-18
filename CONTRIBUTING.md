# Contributing to Voice-Enabled Browser Agent

Thank you for your interest in contributing to the Voice-Enabled Browser Agent! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- A code editor (VS Code, PyCharm, etc.)

### Development Setup
1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/Voice-Enabled-Browser-Agent.git
   cd Voice-Enabled-Browser-Agent
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Set up environment variables:
   ```bash
   cp config.env.example .env
   # Edit .env with your API keys
   ```

## 📝 Development Guidelines

### Code Style
- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Write clear, descriptive variable and function names
- Add docstrings to all public functions and classes

### Project Structure
```
Voice-Enabled-Browser-Agent/
├── main.py                 # Main application entry point
├── smart_voice_controller.py  # Voice controller implementation
├── src/                    # Core modules
│   ├── config.py          # Configuration management
│   ├── voice_processor.py # Deepgram integration
│   ├── intent_parser.py   # LLM-powered parsing
│   ├── browser_automation.py # Browser automation
│   ├── context_manager.py # Session management
│   └── performance_monitor.py # Metrics tracking
├── requirements.txt        # Dependencies
├── README.md              # Project documentation
├── SECURITY.md            # Security guidelines
└── LICENSE                # MIT License
```

### Testing
- Write tests for new features
- Ensure all tests pass before submitting
- Test with and without API keys
- Test error handling and edge cases

## 🐛 Reporting Issues

### Bug Reports
When reporting bugs, please include:
- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Error messages or logs

### Feature Requests
For feature requests, please include:
- Clear description of the feature
- Use case and motivation
- Proposed implementation approach
- Any relevant examples

## 🔧 Making Changes

### Branch Naming
Use descriptive branch names:
- `feature/voice-commands`
- `bugfix/websocket-connection`
- `docs/update-readme`

### Commit Messages
Write clear, descriptive commit messages:
```
feat: add new voice command for scrolling
fix: resolve WebSocket connection timeout
docs: update installation instructions
```

### Pull Request Process
1. Create a feature branch from `main`
2. Make your changes
3. Add tests if applicable
4. Update documentation
5. Run linting and tests
6. Submit a pull request

## 📋 Pull Request Checklist

- [ ] Code follows project style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] No breaking changes (or clearly documented)
- [ ] Security considerations addressed
- [ ] Performance impact assessed

## 🔒 Security Considerations

- Never commit API keys or secrets
- Use environment variables for configuration
- Validate all user inputs
- Follow secure coding practices
- Report security issues privately

## 📚 Documentation

### Code Documentation
- Add docstrings to all public functions
- Include type hints
- Document complex algorithms
- Add inline comments for non-obvious code

### User Documentation
- Update README.md for new features
- Add examples and use cases
- Document configuration options
- Include troubleshooting guides

## 🧪 Testing Guidelines

### Unit Tests
- Test individual functions and methods
- Mock external dependencies
- Test error conditions
- Aim for high code coverage

### Integration Tests
- Test component interactions
- Test with real APIs (when possible)
- Test error handling
- Test performance characteristics

### Manual Testing
- Test voice commands
- Test browser automation
- Test WebSocket communication
- Test error recovery

## 🚀 Release Process

### Version Numbering
We use semantic versioning (MAJOR.MINOR.PATCH):
- MAJOR: Breaking changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes (backward compatible)

### Release Checklist
- [ ] All tests pass
- [ ] Documentation updated
- [ ] Version number updated
- [ ] Changelog updated
- [ ] Security review completed

## 💬 Communication

### Discussion
- Use GitHub Discussions for general questions
- Use Issues for bugs and feature requests
- Use Pull Requests for code changes

### Code Review
- Be constructive and respectful
- Focus on the code, not the person
- Suggest improvements
- Ask questions if something is unclear

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

## 📞 Contact

For questions about contributing, contact:
- **Author**: Hasibur Rashid
- **Email**: atm.hasibur.rashid20367@gmail.com

---

Thank you for contributing to the Voice-Enabled Browser Agent! 🎉
