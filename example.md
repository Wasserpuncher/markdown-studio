# Welcome to Markdown Studio

This is an example document showcasing the features of **Markdown Studio**.

## Features

### Text Formatting

You can use *italic*, **bold**, ***bold italic***, and ~~strikethrough~~ text.

### Lists

**Unordered List:**
- Item 1
- Item 2
  - Nested item
  - Another nested item
- Item 3

**Ordered List:**
1. First item
2. Second item
3. Third item

**Task List:**
- [x] Completed task
- [x] Another completed task
- [ ] Incomplete task
- [ ] Another incomplete task

### Code

**Inline code:** Use `print("Hello")` to output text.

**Code Block:**
```python
def greet(name):
    """Greet someone by name"""
    return f"Hello, {name}!"

print(greet("World"))
```

```javascript
const greet = (name) => {
    return `Hello, ${name}!`;
};

console.log(greet("World"));
```

### Tables

| Feature | Status | Priority |
|---------|--------|----------|
| Live Preview | ✅ Done | High |
| Dark Mode | ✅ Done | High |
| Export HTML | ✅ Done | High |
| PDF Export | 🚧 Planned | Medium |

### Links and Images

Visit [GitHub](https://github.com) for more.

### Blockquotes

> "The best way to predict the future is to invent it."
> 
> — Alan Kay

### Horizontal Rule

---

## Advanced Features

### Nested Lists

1. First level
   - Second level
     - Third level
       - Fourth level
2. Back to first level

### Code with Language

```bash
# Install dependencies
pip install markdown watchdog

# Run the app
python markdown_studio.py preview example.md
```

## Try It Yourself

To preview this file:

```bash
python markdown_studio.py preview example.md
```

To convert to HTML:

```bash
python markdown_studio.py convert example.md --open
```

---

**Enjoy writing with Markdown Studio!** ✨
