# Modern Blog App

A modern, responsive blog application built with Flask and Tailwind CSS that supports Markdown for writing posts.

## Features

- 📝 **Markdown Support**: Write blog posts using Markdown syntax
- 🎨 **Modern UI**: Clean, responsive design with Tailwind CSS
- 👀 **Live Preview**: Preview your Markdown content before publishing
- 🔍 **Syntax Highlighting**: Code blocks with syntax highlighting
- ✏️ **CRUD Operations**: Create, read, update, and delete blog posts
- 📱 **Responsive Design**: Works great on desktop and mobile devices
- 🚀 **Fast & Lightweight**: Simple JSON-based storage for quick setup

## Screenshots

The app features:
- A clean home page showing all blog posts in a card layout
- A markdown editor with live preview functionality
- Individual blog post pages with proper typography
- Edit functionality for existing posts

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd blog_app
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser** and go to `http://localhost:5000`

## Usage

### Creating a Blog Post

1. Click "Write Post" in the navigation
2. Fill in the title and author (optional)
3. Write your content using Markdown syntax
4. Use the "Preview" button to see how your post will look
5. Click "Publish Post" to save

### Markdown Syntax Examples

```markdown
# Main Heading
## Sub Heading

**Bold text** and *italic text*

- Bullet point 1
- Bullet point 2

> This is a blockquote

`Inline code` and code blocks:

```python
def hello_world():
    print("Hello, World!")
```

[Link text](https://example.com)
```

### Managing Posts

- **View**: Click on any post title from the home page
- **Edit**: Click the edit icon on a post card or use the edit button on the post page
- **Delete**: Click the delete icon (with confirmation)

## File Structure

```
blog_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── blogs.json            # Blog data storage (created automatically)
└── templates/            # HTML templates
    ├── base.html         # Base template with navigation
    ├── index.html        # Home page
    ├── create_blog.html  # Create post form
    ├── edit_blog.html    # Edit post form
    └── blog_detail.html  # Individual post view
```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Markdown Processing**: Python-Markdown with syntax highlighting
- **Storage**: JSON file (simple and portable)
- **Icons**: Heroicons (via Tailwind CSS)

## Customization

### Styling
The app uses Tailwind CSS for styling. You can customize the appearance by modifying the CSS classes in the templates.

### Storage
Currently uses JSON file storage. You can easily extend this to use a database by modifying the `load_blogs()` and `save_blogs()` functions in `app.py`.

### Markdown Extensions
The app uses the `codehilite` and `fenced_code` extensions. You can add more extensions by modifying the `markdown_to_html()` function.

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.
