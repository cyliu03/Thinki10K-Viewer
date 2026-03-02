/**
 * Thingi10K STL Web Viewer - Main Application
 * Handles model loading, 3D rendering, and category filtering
 */

import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { STLLoader } from 'three/addons/loaders/STLLoader.js';

// Global state
let allModels = [];
let filteredModels = [];
let categories = [];
let currentCategory = 'all';
let currentIndex = -1;
let scene, camera, renderer, controls;
let currentMesh = null;
let autoRotate = false;
let wireframeMode = false;

// DOM elements - will be initialized when DOM is ready
let elements = {};

function initElements() {
    elements = {
        modelList: document.getElementById('modelList'),
        modelCount: document.getElementById('modelCount'),
        viewer3d: document.getElementById('viewer3d'),
        infoName: document.getElementById('infoName'),
        infoSize: document.getElementById('infoSize'),
        infoVertices: document.getElementById('infoVertices'),
        infoTriangles: document.getElementById('infoTriangles'),
        statusText: document.getElementById('statusText'),
        statsText: document.getElementById('statsText'),
        searchInput: document.getElementById('searchInput'),
        sortSelect: document.getElementById('sortSelect'),
        filterSize: document.getElementById('filterSize'),
        refreshBtn: document.getElementById('refreshBtn'),
        prevBtn: document.getElementById('prevBtn'),
        nextBtn: document.getElementById('nextBtn'),
        autoRotateBtn: document.getElementById('autoRotateBtn'),
        wireframeBtn: document.getElementById('wireframeBtn'),
        resetViewBtn: document.getElementById('resetViewBtn'),
        categoryBar: document.querySelector('.category-bar')
    };

    // Log any missing elements
    for (const [key, value] of Object.entries(elements)) {
        if (!value && key !== 'categoryBar') {
            console.warn(`Element not found: ${key}`);
        }
    }
}

// Initialize the application
async function init() {
    console.log('Initializing app...');

    // Initialize DOM elements first
    initElements();

    // Load categories first
    await loadCategories();
    await loadModels();
    loadStats();
    setupEventListeners();

    // Initialize Three.js if available
    if (typeof THREE !== 'undefined') {
        try {
            initThreeJS();
            console.log('Three.js initialized');
        } catch (error) {
            console.error('Error initializing Three.js:', error);
            if (elements.statusText) elements.statusText.textContent = 'Error initializing 3D viewer';
        }
    } else {
        console.warn('THREE not defined - 3D viewer will not work');
        if (elements.statusText) elements.statusText.textContent = 'Warning: Three.js not loaded';
    }

    console.log('Init complete');
}

// Load categories from API
async function loadCategories() {
    console.log('Loading categories...');

    try {
        const response = await fetch('/api/categories');
        categories = await response.json();
        console.log(`Loaded ${categories.length} categories`);

        // Render category buttons
        renderCategoryButtons();

    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

// Render category buttons
function renderCategoryButtons() {
    if (!elements.categoryBar) return;

    elements.categoryBar.innerHTML = categories.map(cat => `
        <button class="category-btn ${cat.id === currentCategory ? 'active' : ''}" data-category="${cat.id}">
            <span class="cat-icon">${cat.icon}</span>
            <span class="cat-name">${cat.name}</span>
            <span class="cat-count">(${cat.count})</span>
        </button>
    `).join('');

    // Add click handlers
    elements.categoryBar.querySelectorAll('.category-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const category = btn.dataset.category;
            selectCategory(category);
        });
    });
}

// Select a category
async function selectCategory(categoryId) {
    currentCategory = categoryId;
    console.log(`Selected category: ${categoryId}`);

    // Update active state
    document.querySelectorAll('.category-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.category === categoryId);
    });

    // Load models for this category
    await loadModels(categoryId);
}

// Load all models from API (optionally filtered by category)
async function loadModels(categoryId = 'all') {
    console.log(`Loading models for category: ${categoryId}...`);

    if (!elements.modelList || !elements.modelCount) {
        console.error('Required DOM elements not found!');
        return;
    }

    try {
        if (elements.statusText) elements.statusText.textContent = 'Loading models...';

        const url = categoryId === 'all'
            ? '/api/models'
            : `/api/models/${categoryId}`;

        const response = await fetch(url);
        const data = await response.json();

        allModels = data.models || [];
        filteredModels = [...allModels];
        currentIndex = -1;

        elements.modelCount.textContent = filteredModels.length;
        if (elements.statusText) elements.statusText.textContent = `Loaded ${allModels.length} models`;

        console.log('Rendering model list...');
        renderModelList();
        console.log('Done rendering');
    } catch (error) {
        console.error('Error loading models:', error);
        if (elements.statusText) elements.statusText.textContent = 'Error loading models';
        if (elements.modelList) elements.modelList.innerHTML = '<div class="error">Failed to load models. Is the server running?</div>';
    }
}

// Render the model list
function renderModelList() {
    if (!elements.modelList) {
        console.error('modelList element not found!');
        return;
    }

    elements.modelList.innerHTML = '';

    if (filteredModels.length === 0) {
        elements.modelList.innerHTML = '<div class="no-results">No models found</div>';
        return;
    }

    console.log(`Rendering ${filteredModels.length} models...`);

    // Only render first 100 for performance
    const renderLimit = 100;
    const modelsToRender = filteredModels.slice(0, renderLimit);

    modelsToRender.forEach((model, index) => {
        const item = document.createElement('div');
        item.className = 'model-item';
        if (index === currentIndex) {
            item.classList.add('active');
        }

        item.innerHTML = `
            <div class="model-name">${model.name}</div>
            <div class="model-size">${model.size_mb} MB</div>
        `;

        item.addEventListener('click', () => loadModel(index));
        elements.modelList.appendChild(item);
    });

    if (filteredModels.length > renderLimit) {
        const moreInfo = document.createElement('div');
        moreInfo.className = 'more-info';
        moreInfo.textContent = `Showing ${renderLimit} of ${filteredModels.length} models. Use search to find specific models.`;
        elements.modelList.appendChild(moreInfo);
    }

    console.log('Render complete');
}

// Load a specific model
async function loadModel(index) {
    if (index < 0 || index >= filteredModels.length) return;

    currentIndex = index;
    const model = filteredModels[index];

    // Update UI
    document.querySelectorAll('.model-item').forEach((item, i) => {
        item.classList.toggle('active', i === index);
    });

    elements.statusText.textContent = `Loading ${model.name}...`;
    elements.infoName.textContent = model.name;
    elements.infoSize.textContent = `${model.size_mb} MB`;
    elements.infoVertices.textContent = '-';
    elements.infoTriangles.textContent = '-';

    try {
        const response = await fetch(`/api/model/${model.name}`);
        const arrayBuffer = await response.arrayBuffer();

        // Parse STL
        const loader = new STLLoader();
        const geometry = loader.parse(arrayBuffer);

        // Remove previous mesh
        if (currentMesh) {
            scene.remove(currentMesh);
            currentMesh.geometry.dispose();
            currentMesh.material.dispose();
        }

        // Create material - use DoubleSide to render both front and back faces
        const material = new THREE.MeshStandardMaterial({
            color: 0x4a9eff,
            metalness: 0.3,
            roughness: 0.4,
            wireframe: wireframeMode,
            side: THREE.DoubleSide
        });

        // Create mesh
        currentMesh = new THREE.Mesh(geometry, material);
        currentMesh.castShadow = true;
        currentMesh.receiveShadow = true;

        // Center the model
        geometry.computeBoundingBox();
        const center = geometry.boundingBox.getCenter(new THREE.Vector3());

        // Translate geometry so its center is at origin (0, 0, 0)
        geometry.translate(-center.x, -center.y, -center.z);

        // Compute vertex normals for consistent lighting
        geometry.computeVertexNormals();

        // Ensure mesh is at origin
        currentMesh.position.set(0, 0, 0);

        // Scale to fit view
        const size = geometry.boundingBox.getSize(new THREE.Vector3());
        const maxDim = Math.max(size.x, size.y, size.z);
        const scale = 100 / maxDim;
        currentMesh.scale.setScalar(scale);

        scene.add(currentMesh);

        // Update info
        elements.infoVertices.textContent = geometry.attributes.position.count.toLocaleString();
        elements.infoTriangles.textContent = (geometry.index ? geometry.index.count / 3 : geometry.attributes.position.count / 3).toLocaleString();
        elements.statusText.textContent = `Loaded ${model.name}`;

        // Reset camera
        resetView();

    } catch (error) {
        console.error('Error loading model:', error);
        elements.statusText.textContent = `Error loading ${model.name}`;
    }
}

// Navigate to previous/next model
function navigateModel(direction) {
    if (filteredModels.length === 0) return;

    let newIndex = currentIndex + direction;
    if (newIndex < 0) newIndex = filteredModels.length - 1;
    if (newIndex >= filteredModels.length) newIndex = 0;

    loadModel(newIndex);
}

// Reset camera view
function resetView() {
    if (!camera || !controls) return;
    camera.position.set(100, 100, 100);
    camera.lookAt(0, 0, 0);
    controls.reset();
}

// Toggle auto-rotate
function toggleAutoRotate() {
    autoRotate = !autoRotate;
    controls.autoRotate = autoRotate;
    controls.autoRotateSpeed = 2;
    elements.autoRotateBtn.textContent = `Auto-Rotate: ${autoRotate ? 'ON' : 'OFF'}`;
}

// Toggle wireframe mode
function toggleWireframe() {
    wireframeMode = !wireframeMode;
    if (currentMesh) {
        currentMesh.material.wireframe = wireframeMode;
    }
    elements.wireframeBtn.textContent = `Wireframe: ${wireframeMode ? 'ON' : 'OFF'}`;
}

// Filter and sort models
function applyFilters() {
    const searchTerm = elements.searchInput.value.toLowerCase();
    const sortValue = elements.sortSelect.value;
    const filterValue = elements.filterSize.value;

    // Filter
    filteredModels = allModels.filter(model => {
        // Search filter
        const matchesSearch = model.name.toLowerCase().includes(searchTerm);

        // Size filter
        let matchesSize = true;
        if (filterValue === 'small') matchesSize = model.size_mb < 1;
        else if (filterValue === 'medium') matchesSize = model.size_mb >= 1 && model.size_mb <= 5;
        else if (filterValue === 'large') matchesSize = model.size_mb > 5;

        return matchesSearch && matchesSize;
    });

    // Sort
    filteredModels.sort((a, b) => {
        if (sortValue === 'name') return a.name.localeCompare(b.name);
        if (sortValue === 'size_asc') return a.size_mb - b.size_mb;
        if (sortValue === 'size_desc') return b.size_mb - a.size_mb;
        return 0;
    });

    // Reset current index
    currentIndex = -1;

    // Update UI
    elements.modelCount.textContent = filteredModels.length;
    renderModelList();
}

// Load statistics
async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();

        if (stats.categories) {
            elements.statsText.textContent =
                `Total: ${stats.total_models} models | ` +
                `Categories: ${stats.categories.length}`;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Setup event listeners
function setupEventListeners() {
    elements.searchInput.addEventListener('input', applyFilters);
    elements.sortSelect.addEventListener('change', applyFilters);
    elements.filterSize.addEventListener('change', applyFilters);
    elements.refreshBtn.addEventListener('click', () => {
        loadModels(currentCategory);
        loadStats();
    });

    elements.prevBtn.addEventListener('click', () => navigateModel(-1));
    elements.nextBtn.addEventListener('click', () => navigateModel(1));
    elements.autoRotateBtn.addEventListener('click', toggleAutoRotate);
    elements.wireframeBtn.addEventListener('click', toggleWireframe);
    elements.resetViewBtn.addEventListener('click', resetView);

    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowLeft') navigateModel(-1);
        if (e.key === 'ArrowRight') navigateModel(1);
        if (e.key === ' ') { e.preventDefault(); toggleAutoRotate(); }
        if (e.key === 'r' || e.key === 'R') resetView();
    });
}

// Handle window resize
function onWindowResize() {
    const container = elements.viewer3d;
    const width = container.clientWidth;
    const height = container.clientHeight;

    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setSize(width, height);
}

// Animation loop
function animate() {
    requestAnimationFrame(animate);
    controls.update();
    renderer.render(scene, camera);
}

// Initialize Three.js scene
function initThreeJS() {
    if (typeof THREE === 'undefined') {
        console.error('THREE is not defined!');
        return;
    }

    const container = elements.viewer3d;
    const width = container.clientWidth || 800;
    const height = container.clientHeight || 600;

    console.log('Initializing Three.js with size:', width, 'x', height);

    // Scene
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x1a1a2e);

    // Camera
    camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 10000);
    camera.position.set(100, 100, 100);

    // Renderer
    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(width, height);
    renderer.setPixelRatio(window.devicePixelRatio);
    renderer.shadowMap.enabled = true;
    container.innerHTML = '';
    container.appendChild(renderer.domElement);

    // Controls
    controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.05;

    // Lights
    const ambientLight = new THREE.AmbientLight(0x404040, 0.6);
    scene.add(ambientLight);

    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(100, 100, 50);
    directionalLight.castShadow = true;
    scene.add(directionalLight);

    const backLight = new THREE.DirectionalLight(0xffffff, 0.3);
    backLight.position.set(-100, -50, -100);
    scene.add(backLight);

    // Grid helper
    const gridHelper = new THREE.GridHelper(200, 20, 0x444444, 0x333333);
    scene.add(gridHelper);

    // Handle resize
    window.addEventListener('resize', onWindowResize);

    // Animation loop
    animate();
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
