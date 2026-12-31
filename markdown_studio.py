#!/usr/bin/env python3
"""
Markdown Studio - Professional Markdown Editor

Features:
- GitHub-Flavored Markdown support
- Live HTML preview
- Syntax highlighting
- Export to HTML, PDF (via browser), and styled HTML
- Table of contents generation
- Dark/Light theme support
"""

import markdown
import http.server
import socketserver
import webbrowser
import argparse
import sys
import os
from pathlib import Path
from typing import Optional
import threading
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        :root {{
            --bg-primary: #ffffff;
            --bg-secondary: #f6f8fa;
            --text-primary: #24292e;
            --text-secondary: #586069;
            --border-color: #e1e4e8;
            --accent-color: #0366d6;
            --code-bg: #f6f8fa;
            --shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        }}
        
        [data-theme="dark"] {{
            --bg-primary: #0d1117;
            --bg-secondary: #161b22;
            --text-primary: #c9d1d9;
            --text-secondary: #8b949e;
            --border-color: #30363d;
            --accent-color: #58a6ff;
            --code-bg: #161b22;
            --shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
            line-height: 1.6;
            color: var(--text-primary);
            background: var(--bg-primary);
            transition: background 0.3s, color 0.3s;
        }}
        
        .container {{
            max-width: 900px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        
        .header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid var(--border-color);
        }}
        
        .header h1 {{
            font-size: 24px;
            font-weight: 600;
            color: var(--text-primary);
        }}
        
        .theme-toggle {{
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            padding: 8px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.2s;
        }}
        
        .theme-toggle:hover {{
            background: var(--border-color);
        }}
        
        .content {{
            background: var(--bg-primary);
            padding: 40px;
            border-radius: 8px;
            box-shadow: var(--shadow);
        }}
        
        h1, h2, h3, h4, h5, h6 {{
            margin-top: 24px;
            margin-bottom: 16px;
            font-weight: 600;
            line-height: 1.25;
            color: var(--text-primary);
        }}
        
        h1 {{
            font-size: 32px;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 8px;
        }}
        
        h2 {{
            font-size: 24px;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 8px;
        }}
        
        h3 {{ font-size: 20px; }}
        h4 {{ font-size: 16px; }}
        h5 {{ font-size: 14px; }}
        h6 {{ font-size: 13px; color: var(--text-secondary); }}
        
        p {{
            margin-bottom: 16px;
        }}
        
        a {{
            color: var(--accent-color);
            text-decoration: none;
        }}
        
        a:hover {{
            text-decoration: underline;
        }}
        
        code {{
            background: var(--code-bg);
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 85%;
        }}
        
        pre {{
            background: var(--code-bg);
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            margin: 16px 0;
            border: 1px solid var(--border-color);
        }}
        
        pre code {{
            background: none;
            padding: 0;
            font-size: 13px;
            line-height: 1.45;
        }}
        
        blockquote {{
            margin: 16px 0;
            padding: 0 16px;
            border-left: 4px solid var(--border-color);
            color: var(--text-secondary);
        }}
        
        ul, ol {{
            margin: 16px 0;
            padding-left: 32px;
        }}
        
        li {{
            margin: 4px 0;
        }}
        
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 16px 0;
        }}
        
        table th,
        table td {{
            border: 1px solid var(--border-color);
            padding: 8px 12px;
            text-align: left;
        }}
        
        table th {{
            background: var(--bg-secondary);
            font-weight: 600;
        }}
        
        table tr:nth-child(even) {{
            background: var(--bg-secondary);
        }}
        
        hr {{
            height: 2px;
            border: 0;
            background: var(--border-color);
            margin: 24px 0;
        }}
        
        img {{
            max-width: 100%;
            height: auto;
            border-radius: 6px;
            margin: 16px 0;
        }}
        
        .task-list-item {{
            list-style-type: none;
        }}
        
        .task-list-item input {{
            margin-right: 8px;
        }}
        
        .footnote {{
            font-size: 14px;
            color: var(--text-secondary);
        }}
        
        .toc {{
            background: var(--bg-secondary);
            padding: 20px;
            border-radius: 6px;
            margin-bottom: 30px;
            border: 1px solid var(--border-color);
        }}
        
        .toc h2 {{
            margin-top: 0;
            font-size: 18px;
            border: none;
            padding: 0;
        }}
        
        .toc ul {{
            margin-top: 12px;
            padding-left: 20px;
        }}
        
        .meta-info {{
            background: var(--bg-secondary);
            padding: 12px 16px;
            border-radius: 6px;
            margin-bottom: 20px;
            font-size: 14px;
            color: var(--text-secondary);
            border: 1px solid var(--border-color);
        }}
        
        @media print {{
            body {{
                background: white;
                color: black;
            }}
            .header, .theme-toggle, .meta-info {{
                display: none;
            }}
            .content {{
                box-shadow: none;
                padding: 0;
            }}
        }}
    </style>
    <script>
        function toggleTheme() {{
            const html = document.documentElement;
            const currentTheme = html.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            html.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            const button = document.querySelector('.theme-toggle');
            button.textContent = newTheme === 'dark' ? '☀️ Light Mode' : '🌙 Dark Mode';
        }}
        
        document.addEventListener('DOMContentLoaded', function() {{
            const savedTheme = localStorage.getItem('theme') || 'light';
            document.documentElement.setAttribute('data-theme', savedTheme);
            
            const button = document.querySelector('.theme-toggle');
            button.textContent = savedTheme === 'dark' ? '☀️ Light Mode' : '🌙 Dark Mode';
            
            // Auto-refresh in preview mode
            if (window.location.search.includes('preview=true')) {{
                setInterval(function() {{
                    fetch(window.location.href)
                        .then(response => response.text())
                        .then(html => {{
                            const parser = new DOMParser();
                            const doc = parser.parseFromString(html, 'text/html');
                            const newContent = doc.querySelector('.content').innerHTML;
                            const currentContent = document.querySelector('.content').innerHTML;
                            
                            if (newContent !== currentContent) {{
                                document.querySelector('.content').innerHTML = newContent;
                            }}
                        }});
                }}, 2000);
            }}
        }});
    </script>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📝 {title}</h1>
            <button class="theme-toggle" onclick="toggleTheme()">🌙 Dark Mode</button>
        </div>
        
        {meta_info}
        
        <div class="content">
            {content}
        </div>
    </div>
</body>
</html>
"""


class MarkdownConverter:
    """Convert Markdown to HTML with GitHub-Flavored Markdown support"""
    
    def __init__(self):
        self.md = markdown.Markdown(
            extensions=[
                'extra',
                'codehilite',
                'toc',
                'tables',
                'fenced_code',
                'nl2br',
                'sane_lists'
            ],
            extension_configs={
                'codehilite': {
                    'css_class': 'highlight',
                    'linenums': False
                },
                'toc': {
                    'title': 'Table of Contents'
                }
            }
        )
    
    def convert(self, markdown_text: str) -> str:
        """Convert markdown to HTML"""
        return self.md.convert(markdown_text)
    
    def reset(self):
        """Reset markdown processor"""
        self.md.reset()


class MarkdownFileHandler(FileSystemEventHandler):
    """Watch markdown file for changes"""
    
    def __init__(self, filepath: Path, callback):
        self.filepath = filepath
        self.callback = callback
        self.last_modified = 0
    
    def on_modified(self, event):
        if event.src_path == str(self.filepath):
            # Debounce rapid changes
            current_time = time.time()
            if current_time - self.last_modified > 0.5:
                self.last_modified = current_time
                self.callback()


class PreviewServer:
    """HTTP server for live preview"""
    
    def __init__(self, html_content: str, port: int = 8000):
        self.html_content = html_content
        self.port = port
        self.server = None
    
    def update_content(self, html_content: str):
        """Update preview content"""
        self.html_content = html_content
    
    def create_handler(self):
        """Create request handler with access to content"""
        html_content = self.html_content
        
        class RequestHandler(http.server.SimpleHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(html_content.encode('utf-8'))
            
            def log_message(self, format, *args):
                pass  # Suppress logs
        
        return RequestHandler
    
    def start(self):
        """Start preview server"""
        Handler = self.create_handler()
        self.server = socketserver.TCPServer(('', self.port), Handler)
        self.server.timeout = 1
        
        def serve():
            while True:
                self.server.handle_request()
        
        thread = threading.Thread(target=serve, daemon=True)
        thread.start()


def read_markdown_file(filepath: Path) -> str:
    """Read markdown file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def write_html_file(filepath: Path, content: str):
    """Write HTML file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ HTML exported to: {filepath}")
    except Exception as e:
        print(f"Error writing file: {e}")
        sys.exit(1)


def generate_html(markdown_text: str, title: str, show_meta: bool = False) -> str:
    """Generate complete HTML from markdown"""
    converter = MarkdownConverter()
    html_content = converter.convert(markdown_text)
    
    meta_info = ""
    if show_meta:
        word_count = len(markdown_text.split())
        char_count = len(markdown_text)
        lines = len(markdown_text.split('\n'))
        
        meta_info = f"""
        <div class="meta-info">
            📊 {word_count:,} words · {char_count:,} characters · {lines} lines
        </div>
        """
    
    return HTML_TEMPLATE.format(
        title=title,
        content=html_content,
        meta_info=meta_info
    )


def convert_command(args):
    """Handle convert command"""
    input_path = Path(args.input)
    
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        return 1
    
    markdown_text = read_markdown_file(input_path)
    title = args.title or input_path.stem
    
    html = generate_html(markdown_text, title, show_meta=args.meta)
    
    if args.output:
        output_path = Path(args.output)
    else:
        output_path = input_path.with_suffix('.html')
    
    if output_path.exists() and input_path.samefile(output_path):
        print("Error: The HTML output would overwrite the input file.")
        return 1

    write_html_file(output_path, html)
    
    if args.open:
        webbrowser.open(output_path.absolute().as_uri())
        print(f"✓ Opened in browser")
    
    return 0


def preview_command(args):
    """Handle preview command"""
    input_path = Path(args.input)
    
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        return 1
    
    title = args.title or input_path.stem
    port = args.port
    
    print(f"🚀 Starting live preview server...")
    print(f"📝 Watching: {input_path}")
    print(f"🌐 Preview: http://localhost:{port}")
    print(f"\nPress Ctrl+C to stop\n")
    
    # Initial conversion
    markdown_text = read_markdown_file(input_path)
    html = generate_html(markdown_text, title, show_meta=True)
    
    # Start server
    server = PreviewServer(html, port)
    server.start()
    
    # Open browser
    webbrowser.open(f"http://localhost:{port}?preview=true")
    
    # Watch for changes
    def on_change():
        try:
            markdown_text = read_markdown_file(input_path)
            html = generate_html(markdown_text, title, show_meta=True)
            server.update_content(html)
            print(f"✓ Updated preview ({time.strftime('%H:%M:%S')})")
        except Exception as e:
            print(f"Error updating preview: {e}")
    
    event_handler = MarkdownFileHandler(input_path, on_change)
    observer = Observer()
    observer.schedule(event_handler, str(input_path.parent), recursive=False)
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n✓ Preview server stopped")
        observer.stop()
        observer.join()
    
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Markdown Studio - Professional Markdown Editor",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert markdown to HTML
  %(prog)s convert README.md
  
  # Convert and open in browser
  %(prog)s convert README.md --open
  
  # Live preview with auto-refresh
  %(prog)s preview document.md
  
  # Custom output file
  %(prog)s convert input.md --output docs/output.html
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Convert command
    convert_parser = subparsers.add_parser('convert', help='Convert markdown to HTML')
    convert_parser.add_argument('input', help='Input markdown file')
    convert_parser.add_argument('--output', '-o', help='Output HTML file')
    convert_parser.add_argument('--title', '-t', help='Document title')
    convert_parser.add_argument('--open', action='store_true', help='Open in browser after conversion')
    convert_parser.add_argument('--meta', action='store_true', help='Show document metadata')
    
    # Preview command
    preview_parser = subparsers.add_parser('preview', help='Live preview with auto-refresh')
    preview_parser.add_argument('input', help='Input markdown file')
    preview_parser.add_argument('--title', '-t', help='Document title')
    preview_parser.add_argument('--port', '-p', type=int, default=8000, help='Server port (default: 8000)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    try:
        if args.command == 'convert':
            return convert_command(args)
        elif args.command == 'preview':
            return preview_command(args)
    except KeyboardInterrupt:
        print("\n\nInterrupted")
        return 130
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
