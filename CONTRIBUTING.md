# Contributing to Image Patch Mapping

First off, **thank you** for considering contributing! 🎉

This project is open to everyone, and we appreciate any help — whether it's fixing a typo, improving documentation, adding new features, or reporting bugs.

## 📋 Table of Contents

- [How Can I Contribute?](#how-can-i-contribute)
- [Getting Started](#getting-started)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)

---

## 🤔 How Can I Contribute?

### 🐛 Reporting Bugs

Found a bug? Please help us fix it!

1. **Check existing issues** to see if it's already reported
2. If not, [open a new issue](../../issues/new?template=bug_report.md)
3. Include:
   - A clear title and description
   - Steps to reproduce the bug
   - Expected vs. actual behavior
   - Your environment (Python version, OS, etc.)

### 💡 Suggesting Features

Have an idea to make this project better?

1. [Open a feature request](../../issues/new?template=feature_request.md)
2. Describe the feature and why it would be useful
3. Share any examples or references if applicable

### 📝 Improving Documentation

Documentation improvements are always welcome! This includes:
- Fixing typos or grammar
- Adding examples
- Clarifying explanations
- Translating to other languages

### 🔧 Contributing Code

Ready to write some code? Awesome! Here's how:

1. Look for issues labeled `good first issue` or `help wanted`
2. Comment on the issue to let others know you're working on it
3. Fork the repo and create your branch
4. Make your changes
5. Submit a pull request

---

## 🚀 Getting Started

### Setting Up Your Development Environment

```bash
# 1. Fork the repository on GitHub

# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/image-patch-mapping.git
cd image-patch-mapping

# 3. Add the original repo as upstream
git remote add upstream https://github.com/ORIGINAL_OWNER/image-patch-mapping.git

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create a branch for your changes
git checkout -b feature/your-feature-name
```

### Running the Scripts

```bash
# Run any script to test your changes
python canny_edge.py
python template_matching.py
```

---

## 🔀 Pull Request Process

1. **Update your fork** with the latest changes from upstream:
   ```bash
   git fetch upstream
   git merge upstream/main
   ```

2. **Make your changes** in a dedicated branch

3. **Test your changes** to ensure they work correctly

4. **Commit with a clear message**:
   ```bash
   git commit -m "Add: Brief description of what you added"
   # or
   git commit -m "Fix: Brief description of what you fixed"
   ```

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request** with:
   - A clear title
   - Description of what you changed and why
   - Reference to any related issues

7. **Respond to feedback** — we may ask for changes before merging

---

## 🎨 Style Guidelines

### Python Code Style

- Follow [PEP 8](https://pep8.org/) style guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and small

### Example

```python
def detect_edges(image, low_threshold=100, high_threshold=200):
    """
    Detect edges in an image using Canny edge detection.
    
    Args:
        image: Input image (numpy array)
        low_threshold: Lower bound for hysteresis
        high_threshold: Upper bound for hysteresis
    
    Returns:
        Edge-detected image
    """
    return cv2.Canny(image, low_threshold, high_threshold)
```

### Commit Messages

Use clear, descriptive commit messages:

- `Add: New template matching visualization`
- `Fix: Edge detection threshold issue`
- `Docs: Update README with examples`
- `Refactor: Simplify patch detection logic`

---

## 🎉 Your First Contribution

Not sure where to start? Here are some ideas:

1. **Add docstrings** to existing functions
2. **Create example scripts** showing how to use features
3. **Improve error handling** in existing code
4. **Add unit tests** for functions
5. **Update README** with better examples

---

## ❓ Questions?

Feel free to:
- Open an issue with your question
- Start a discussion in the Discussions tab
- Reach out to maintainers

---

**Thank you for contributing!** Every contribution, no matter how small, makes a difference. 💪
