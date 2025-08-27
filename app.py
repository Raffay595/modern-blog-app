from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import markdown
import os
import json
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Configuration
BLOG_DATA_FILE = 'blogs.json'

def load_blogs():
    """Load blogs from JSON file"""
    if os.path.exists(BLOG_DATA_FILE):
        with open(BLOG_DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_blogs(blogs):
    """Save blogs to JSON file"""
    with open(BLOG_DATA_FILE, 'w') as f:
        json.dump(blogs, f, indent=2)

def markdown_to_html(markdown_text):
    """Convert markdown to HTML"""
    return markdown.markdown(markdown_text, extensions=['codehilite', 'fenced_code'])

@app.route('/')
def index():
    """Home page showing all blogs"""
    blogs = load_blogs()
    # Sort blogs by date (newest first)
    blogs.sort(key=lambda x: x['created_at'], reverse=True)
    return render_template('index.html', blogs=blogs)

@app.route('/blog/<blog_id>')
def view_blog(blog_id):
    """View individual blog post"""
    blogs = load_blogs()
    blog = next((b for b in blogs if b['id'] == blog_id), None)
    if not blog:
        flash('Blog post not found', 'error')
        return redirect(url_for('index'))
    
    # Convert markdown to HTML
    blog['content_html'] = markdown_to_html(blog['content'])
    return render_template('blog_detail.html', blog=blog)

@app.route('/create', methods=['GET', 'POST'])
def create_blog():
    """Create new blog post"""
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        author = request.form.get('author', 'Anonymous')
        
        if not title or not content:
            flash('Title and content are required', 'error')
            return render_template('create_blog.html')
        
        # Create new blog post
        blog = {
            'id': str(uuid.uuid4()),
            'title': title,
            'content': content,
            'author': author,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        
        # Save to file
        blogs = load_blogs()
        blogs.append(blog)
        save_blogs(blogs)
        
        flash('Blog post created successfully!', 'success')
        return redirect(url_for('view_blog', blog_id=blog['id']))
    
    return render_template('create_blog.html')

@app.route('/edit/<blog_id>', methods=['GET', 'POST'])
def edit_blog(blog_id):
    """Edit existing blog post"""
    blogs = load_blogs()
    blog = next((b for b in blogs if b['id'] == blog_id), None)
    
    if not blog:
        flash('Blog post not found', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        blog['title'] = request.form.get('title')
        blog['content'] = request.form.get('content')
        blog['author'] = request.form.get('author')
        blog['updated_at'] = datetime.now().isoformat()
        
        save_blogs(blogs)
        flash('Blog post updated successfully!', 'success')
        return redirect(url_for('view_blog', blog_id=blog_id))
    
    return render_template('edit_blog.html', blog=blog)

@app.route('/delete/<blog_id>', methods=['POST'])
def delete_blog(blog_id):
    """Delete blog post"""
    blogs = load_blogs()
    blogs = [b for b in blogs if b['id'] != blog_id]
    save_blogs(blogs)
    flash('Blog post deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/preview', methods=['POST'])
def preview_markdown():
    """Preview markdown content as HTML"""
    content = request.json.get('content', '')
    html = markdown_to_html(content)
    return jsonify({'html': html})

if __name__ == '__main__':
    app.run(debug=True)
