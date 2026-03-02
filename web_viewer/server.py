"""
Thingi10K STL Web Viewer - Flask Backend Server
Serves STL files and metadata for the web-based 3D viewer
"""

from flask import Flask, send_from_directory, jsonify, render_template
import os
import re
from pathlib import Path

app = Flask(__name__, static_folder='static', template_folder='templates')

# Configuration
STL_DIR = Path(r"e:\Thingi10K\stl_models")

# Category definitions
CATEGORIES = {
    'all': {'name': '全部', 'desc': '所有模型', 'icon': '📁'},
    'geometric': {'name': '几何图形', 'desc': '基础几何形状 (UID 200200-200319)', 'icon': '🔷'},
    'tiny': {'name': '超小型', 'desc': '小于 0.1 MB', 'icon': '📌'},
    'small': {'name': '小型', 'desc': '0.1 - 1 MB', 'icon': '📦'},
    'medium': {'name': '中型', 'desc': '1 - 5 MB', 'icon': '📪'},
    'large': {'name': '大型', 'desc': '大于 5 MB', 'icon': '🚚'},
}

# Global cache
model_tags_cache = None
category_models_cache = None
_cache_built = False

def get_file_size_mb(filepath):
    """Get file size in MB"""
    size_bytes = os.path.getsize(filepath)
    return round(size_bytes / (1024 * 1024), 2)

def get_size_category(size_mb):
    """Determine category based on file size"""
    if size_mb < 0.1:
        return 'tiny'
    elif size_mb < 1:
        return 'small'
    elif size_mb <= 5:
        return 'medium'
    else:
        return 'large'
    return None

def build_category_cache():
    """Build cache of models in each category"""
    global category_models_cache, _cache_built

    # Check if already built
    if category_models_cache is not None and _cache_built:
        return category_models_cache

    stl_files = list(STL_DIR.glob("*.stl"))

    # Initialize cache dictionary
    category_models_cache = {cat_id: [] for cat_id in CATEGORIES}

    # Categorize each model
    for f in stl_files:
        filename = f.name
        uid_match = re.search(r'thingi10k_(\d+)\.stl', filename)

        if not uid_match:
            continue

        uid = int(uid_match.group(1))
        size_mb = get_file_size_mb(f)

        model_info = {
            'name': filename,
            'uid': str(uid),
            'size_mb': size_mb,
            'size_bytes': f.stat().st_size
        }

        # Add to 'all' category
        category_models_cache['all'].append(model_info)

        # Add to size-based category
        size_cat = get_size_category(size_mb)
        if size_cat:
            category_models_cache[size_cat].append(model_info)

        # Add to geometric category (our generated models)
        if 200200 <= uid <= 200319:
            category_models_cache['geometric'].append(model_info)

    # Sort models in each category
    for cat_id in category_models_cache:
        category_models_cache[cat_id].sort(key=lambda x: x['name'])

    _cache_built = True
    return category_models_cache

def get_all_models():
    """Get all STL models with metadata"""
    models = build_category_cache().get('all', [])
    return models

@app.route('/')
def index():
    """Serve the main viewer page"""
    return render_template('index.html')

@app.route('/test')
def test():
    """Test page for debugging"""
    return render_template('test.html')

@app.route('/api/categories')
def api_categories():
    """Get available categories with model counts"""
    category_cache = build_category_cache()

    categories = []
    for cat_id, cat_info in CATEGORIES.items():
        models = category_cache.get(cat_id, [])
        categories.append({
            'id': cat_id,
            'name': cat_info['name'],
            'icon': cat_info['icon'],
            'count': len(models)
        })

    return jsonify(categories)

@app.route('/api/models')
def api_models():
    """Get list of all STL models with metadata"""
    models = get_all_models()
    return jsonify({
        'count': len(models),
        'models': models
    })

@app.route('/api/models/<category_id>')
def api_models_by_category(category_id):
    """Get models filtered by category"""
    category_cache = build_category_cache()

    if category_id not in CATEGORIES:
        return jsonify({'error': 'Invalid category'}), 400

    models = category_cache.get(category_id, [])

    return jsonify({
        'category': CATEGORIES[category_id]['name'],
        'count': len(models),
        'models': models
    })

@app.route('/api/model/<filename>')
def api_model(filename):
    """Serve a specific STL file"""
    return send_from_directory(str(STL_DIR), filename)

@app.route('/api/stats')
def api_stats():
    """Get statistics about the model collection"""
    category_cache = build_category_cache()

    stats = {
        'total_models': len(category_cache.get('all', [])),
        'categories': []
    }

    for cat_id, cat_info in CATEGORIES.items():
        if cat_id == 'all':
            continue
        models = category_cache.get(cat_id, [])
        stats['categories'].append({
            'id': cat_id,
            'name': cat_info['name'],
            'icon': cat_info['icon'],
            'count': len(models)
        })

    return jsonify(stats)

if __name__ == '__main__':
    print("=" * 60)
    print("Thingi10K STL Web Viewer")
    print("=" * 60)
    print(f"STL Directory: {STL_DIR}")
    print(f"Directory exists: {STL_DIR.exists()}")

    # Count STL files
    stl_count = len(list(STL_DIR.glob("*.stl")))
    print(f"Found {stl_count} STL files")

    # Build category cache
    print("Building category cache...")
    build_category_cache()
    print(f"Categories loaded: {len(CATEGORIES)}")

    for cat_id, cat_info in CATEGORIES.items():
        count = len(category_models_cache.get(cat_id, []))
        # ASCII-safe output for Windows console
        try:
            print(f"  {cat_info['icon']} {cat_info['name']}: {count} models")
        except UnicodeEncodeError:
            print(f"  * {cat_info['name']}: {count} models")

    print("\nStarting server...")
    print("Open your browser to: http://localhost:5000")
    print("=" * 60)

    app.run(host='127.0.0.1', port=5001, debug=False)
