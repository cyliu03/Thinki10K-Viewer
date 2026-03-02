# Thingi10K STL Web Viewer

A web-based 3D STL model viewer built with Three.js and Flask, featuring category filtering and search functionality.

![Viewer Screenshot](https://via.placeholder.com/800x400/1a1a2e/4a9eff?text=STL+Web+Viewer)

## Features

- 🌐 Web-based 3D viewer powered by Three.js
- 📂 Category filtering by size and shape type
- 🔍 Search and filter by name, size, sort order
- 🎨 Double-sided rendering with wireframe mode
- 🔄 Auto-rotate and model centering
- ⚡ Fast loading with model caching

## Quick Start

### Option 1: Use Generated Geometric Models (Recommended for Testing)

This will generate 119 geometric shapes instantly - no download required:

```bash
# Install dependencies
pip install flask numpy numpy-stl

# Generate geometric models
python generate_diverse_models.py

# Start server
cd web_viewer
python server.py
```

Then open **http://localhost:5001** and browse the "Geometric" category!

### Option 2: Download Thingi10K Dataset

For the full dataset of 10,000+ models:

```bash
# Download the dataset (~35 GB)
python download_models.py

# Start server
cd web_viewer
python server.py
```

## Categories

| Category | Description | Count |
|----------|-------------|-------|
| All 📁 | All STL models | ~10,000 |
| Geometric 🔷 | Generated geometric shapes | 119 |
| Tiny 📌 | < 0.1 MB | ~2,500 |
| Small 📦 | 0.1 - 1 MB | ~4,100 |
| Medium 📪 | 1 - 5 MB | ~2,000 |
| Large 🚚 | > 5 MB | ~1,400 |

## Project Structure

```
Thinki10K-Viewer/
├── web_viewer/
│   ├── server.py           # Flask backend server
│   ├── templates/
│   │   └── index.html      # Main viewer page
│   └── static/
│       ├── js/
│       │   └── app.js      # Three.js frontend application
│       └── css/
│           └── style.css   # Styles
├── stl_models/             # STL model files (generated or downloaded)
├── generate_diverse_models.py  # Generate 119 geometric models
├── download_models.py      # Download Thingi10K dataset (optional)
├── README.md
└── LICENSE
```

## Generate Geometric Models

Run the included script to generate 119 geometric shapes instantly:

```bash
python generate_diverse_models.py
```

Generated shapes include:
- **Spheres**: Smooth, faceted (6/8-sided)
- **Boxes**: Cube, plates, towers, beams
- **Cylinders**: Standard, disks, rods, coins, barrels
- **Cones**: Standard, flat, tall, pyramid-style
- **Torus**: Standard, thick, thin, square/hex/triangle
- **Platonic Solids**: Tetrahedron, octahedron, icosahedron, dodecahedron
- **Prisms**: Triangular, pentagonal, hexagonal, octagonal
- **Pyramids**: Square, triangular, hexagonal, pentagonal
- **Special Shapes**: Star prisms, twisted prisms, saddles, waves
- **Organic**: Mountains, eggs, hearts, vases, baskets, flowers
- **Mechanical**: Gears, springs, DNA helix, stairs, propellers
- **Mathematical**: Mobius strip, honeycomb, Rubik's cube

## Download Full Dataset (Optional)

To download the complete Thingi10K dataset:

```bash
python download_models.py
```

> **Note:** The full dataset is ~35 GB and contains 10,000+ models from Thingiverse.
> Download time varies based on connection speed.

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/categories` | Get all categories with model counts |
| `GET /api/models` | Get all models list |
| `GET /api/models/<category>` | Get models by category |
| `GET /api/model/<filename>` | Download specific STL file |
| `GET /api/stats` | Get collection statistics |

### Example API Response

```json
{
  "count": 119,
  "models": [
    {
      "name": "thingi10k_200200.stl",
      "size_mb": 0.05,
      "uid": "200200"
    }
  ]
}
```

## Technology Stack

- **Backend**: Python 3, Flask
- **Frontend**: JavaScript (ES6 Modules), Three.js
- **3D Format**: STL (Stereolithography)
- **Libraries**: numpy, numpy-stl

## Configuration

Edit `web_viewer/server.py` to change:
- STL model directory (default: `e:\Thingi10K\stl_models`)
- Server port (default: 5001)
- Category definitions

## Troubleshooting

**Models appear black:**
- Fixed with double-sided rendering (`side: THREE.DoubleSide`)
- Vertex normals are auto-computed

**Models not centered:**
- Fixed with geometry translation to origin
- Auto-scaling to fit view

**Category not loading:**
- Ensure server cache is rebuilt (restart server)
- Check STL files match naming pattern `thingi10k_<UID>.stl`

## License

MIT License

## Acknowledgments

- Full dataset from [Thingi10K Dataset](https://ten-things.github.io/)
- 3D rendering with [Three.js](https://threejs.org/)
