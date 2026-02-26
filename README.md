# Markdown Studio

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

Professional Markdown editor with live preview, syntax highlighting, and beautiful HTML export. Perfect for creating documentation, README files, blog posts, and technical writing.

## Features

- **📝 GitHub-Flavored Markdown**: Full support for GFM syntax
- **🔴 Live Preview**: Real-time preview with auto-refresh
- **🎨 Beautiful Themes**: Dark and light mode with smooth transitions
- **📊 Document Stats**: Word count, character count, and line numbers
- **📦 Export Options**: Clean HTML with embedded styles
- **🔍 Syntax Highlighting**: Code blocks with proper highlighting
- **📑 Table of Contents**: Auto-generated TOC from headings
- **⚡ Fast & Lightweight**: Pure Python with minimal dependencies
- **🖨️ Print-Friendly**: Optimized CSS for printing/PDF export

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Quick Start

```bash
# Clone the repository
git clone https://github.com/Wasserpuncher/markdown-studio.git
cd markdown-studio

# Install dependencies
pip install -r requirements.txt

# Make executable (Unix/Linux/macOS)
chmod +x markdown_studio.py

# Run
python markdown_studio.py --help
```

### Install Dependencies Only

```bash
pip install markdown watchdog
```

## Usage

### Convert Markdown to HTML

Basic conversion:

```bash
python markdown_studio.py convert README.md
```

This creates `README.html` in the same directory.

**With custom output:**
```bash
python markdown_studio.py convert input.md --output docs/output.html
```

**Open in browser immediately:**
```bash
python markdown_studio.py convert README.md --open
```

**With document metadata:**
```bash
python markdown_studio.py convert document.md --meta
```

**Custom title:**
```bash
python markdown_studio.py convert doc.md --title "My Amazing Document"
```

### Live Preview Mode

Start live preview server with auto-refresh:

```bash
python markdown_studio.py preview document.md
```

The preview automatically:
- Opens in your default browser
- Watches for file changes
- Refreshes every 2 seconds
- Shows document statistics

**Custom port:**
```bash
python markdown_studio.py preview document.md --port 3000
```

**Stop the server:**
Press `Ctrl+C` in the terminal

## Supported Markdown Features

### Basic Syntax

- **Headings**: `# H1` through `###### H6`
- **Bold**: `**bold**` or `__bold__`
- **Italic**: `*italic*` or `_italic_`
- **Links**: `[text](url)`
- **Images**: `![alt](url)`
- **Lists**: Ordered and unordered
- **Blockquotes**: `> quote`
- **Horizontal Rules**: `---` or `***`

### Extended Syntax (GitHub-Flavored)

**Tables:**
```markdown
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |
```

**Task Lists:**
```markdown
- [x] Completed task
- [ ] Incomplete task
```

**Fenced Code Blocks:**
```markdown
```python
print("Hello, World!")
```
```

**Strikethrough:**
```markdown
~~strikethrough~~
```

**Footnotes:**
```markdown
Text with footnote[^1]

[^1]: Footnote content
```

## Output Examples

### Light Theme

Clean, GitHub-inspired design with:
- Readable typography
- Subtle shadows
- Proper spacing
- Syntax-highlighted code blocks

### Dark Theme

Eye-friendly dark mode with:
- Reduced eye strain
- High contrast text
- Dimmed backgrounds
- Preserved readability

### Print/PDF

Optimized for printing:
- Removes decorative elements
- Clean, professional layout
- Proper page breaks
- Black text on white background

## Use Cases

### Documentation

```bash
# Generate documentation
python markdown_studio.py convert API.md --title "API Documentation" --meta
```

### README Files

```bash
# Preview README while editing
python markdown_studio.py preview README.md
```

### Blog Posts

```bash
# Convert blog post to HTML
python markdown_studio.py convert post.md --output blog/new-post.html --open
```

### Technical Writing

```bash
# Live preview for technical documents
python markdown_studio.py preview technical-guide.md --port 8080
```

### Presentations

```bash
# Export slides as HTML
python markdown_studio.py convert slides.md --title "Presentation" --meta
```

## Features in Detail

### Live Preview

- **Real-time Updates**: See changes as you type (2-second refresh)
- **Auto-open Browser**: Automatically opens preview in default browser
- **File Watching**: Monitors file for changes using watchdog
- **Debouncing**: Prevents excessive refreshes

### Theming

- **Persistent Theme**: Saves preference to localStorage
- **Smooth Transitions**: Animated theme switching
- **CSS Variables**: Easy customization
- **System Font Stack**: Uses native system fonts

### Code Highlighting

- **Multiple Languages**: Python, JavaScript, Java, C++, and more
- **Line Numbers**: Optional line numbering
- **Syntax Colors**: Language-specific highlighting
- **Copy-Friendly**: Easy to copy code snippets

### Export Quality

- **Embedded Styles**: No external CSS dependencies
- **Self-Contained**: Single HTML file with everything
- **Mobile-Responsive**: Works on all screen sizes
- **SEO-Friendly**: Semantic HTML structure

## Command-Line Reference

### Convert Command

```bash
markdown_studio.py convert <input> [options]

Positional:
  input              Input markdown file

Options:
  --output, -o       Output HTML file (default: input.html)
  --title, -t        Document title (default: filename)
  --open             Open in browser after conversion
  --meta             Show document metadata (words, chars, lines)
```

### Preview Command

```bash
markdown_studio.py preview <input> [options]

Positional:
  input              Input markdown file

Options:
  --title, -t        Document title (default: filename)
  --port, -p         Server port (default: 8000)
```

## Tips & Tricks

### Workflow for Writing

1. Open preview in one window: `python markdown_studio.py preview doc.md`
2. Edit markdown in your favorite editor
3. See changes instantly in browser
4. When done, convert: `python markdown_studio.py convert doc.md --open`

### Custom Styling

Edit the `HTML_TEMPLATE` in `markdown_studio.py` to customize:
- Colors (CSS variables in `:root`)
- Fonts (change `font-family`)
- Spacing (adjust margins/padding)
- Layout (modify `.container` max-width)

### PDF Export

```bash
# Convert to HTML first
python markdown_studio.py convert document.md --open

# In browser: File > Print > Save as PDF
# Or use browser's "Print to PDF" feature
```

### Batch Conversion

```bash
# Convert all markdown files in directory
for file in *.md; do
    python markdown_studio.py convert "$file"
done
```

## Requirements

- **Python**: 3.7 or higher
- **markdown**: Markdown parser with extensions
- **watchdog**: File system monitoring for live preview

## Troubleshooting

**Port already in use:**
```bash
# Use a different port
python markdown_studio.py preview doc.md --port 8080
```

**Preview not updating:**
- Save the file after editing
- Check terminal for errors
- Refresh browser manually (F5)

**Missing dependencies:**
```bash
pip install -r requirements.txt
```

**File not found:**
```bash
# Use absolute or relative path
python markdown_studio.py convert /full/path/to/file.md
```

## Contributing

Contributions welcome! Areas for improvement:

- Additional markdown extensions
- More theme options
- Custom CSS templates
- Plugin system
- Markdown validation
- Spell checking

## License

MIT License - see LICENSE file for details

## Author

Created by [Wasserpuncher](https://github.com/Wasserpuncher)

## Roadmap

- [ ] Multiple theme presets
- [ ] Custom CSS injection
- [ ] Markdown validation/linting
- [ ] Split-screen editor mode
- [ ] Export to PDF directly
- [ ] Presentation mode
- [ ] Collaborative editing
- [ ] Markdown templates
- [ ] Image optimization
- [ ] YAML front-matter support

---

**Write beautiful documentation with Markdown Studio ✨**
