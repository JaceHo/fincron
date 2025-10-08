# Contributing to Fincron

Fincron is built on the principle that "a system that can run every day is a good system." We welcome contributions that uphold this philosophy of reliability, simplicity, and consistency.

## How to Contribute

### Reporting Issues

- **Bug Reports**: Focus on reliability issues that prevent daily execution
- **Feature Requests**: Must align with Unix philosophy of simplicity
- **Documentation**: Help make the system more understandable

### Development Guidelines

#### 1. Reliability First
- Every change must maintain daily execution reliability
- Test with various trading calendars and edge cases
- Ensure fallback mechanisms work

#### 2. Unix Philosophy
- Do one thing and do it well
- Write programs that work together
- Prefer text interfaces for human readability
- Make every program a filter

#### 3. Simplicity
- Minimal dependencies
- Clear, readable code
- Comprehensive but concise documentation
- Predictable behavior

#### 4. Testing
```bash
# Test trading day detection
./bin/is_trading_day.py

# Test different exchanges
CHINA_EXCHANGE=XSHG ./bin/is_trading_day.py
CHINA_EXCHANGE=XSES ./bin/is_trading_day.py
CHINA_EXCHANGE=XHKG ./bin/is_trading_day.py
```

## Development Setup

```bash
# Clone and setup
git clone <repository-url>
cd fincron
pip install -r requirements.txt

# Make scripts executable
chmod +x bin/is_trading_day.py
chmod +x bin/execute_trading_tasks.sh

# Test installation
./bin/is_trading_day.py
```

## Code Standards

### Python Code (is_trading_day.py)
- Follow PEP 8 style guidelines
- Use type hints where helpful
- Comprehensive error handling
- Clear function documentation

### Shell Scripts (execute_trading_tasks.sh)
- Use `#!/bin/bash` shebang
- Quote variables properly
- Handle errors gracefully
- Provide meaningful output

### Systemd Files
- Use absolute paths
- Include proper documentation
- Set appropriate permissions
- Include environment variables

## Submitting Changes

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/description`
3. **Test thoroughly**: Especially with different exchange calendars
4. **Commit changes**: Clear, descriptive commit messages
5. **Pull Request**: Explain the change and its impact on reliability

## Areas for Contribution

### Exchange Support
- Additional Chinese exchanges
- International market calendars
- Custom holiday calendars

### Features
- Configuration file support
- Advanced logging options
- Monitoring and alerting
- Backup mechanisms

### Documentation
- Translation to other languages
- Additional usage examples
- Performance tuning guides
- Troubleshooting guides

### Testing
- Automated test suite
- Continuous integration
- Performance benchmarks
- Exchange calendar validation

## The Daily Test

Every contribution should pass "the daily test":

> "Will this change help the system run reliably every trading day?"

If the answer is yes, we welcome your contribution. If there's any doubt about reliability, let's discuss and improve it together.

## License

By contributing to Fincron, you agree that your contributions will be dedicated to the public domain under the CC0 license, embodying the true spirit of open source collaboration.

---

*"A system that can run every day is a good system."* - Unix Philosophy