// Smart Grocery Recommendation System - Main Frontend Engine
document.addEventListener('DOMContentLoaded', () => {
    // Global Application State
    const state = {
        allProducts: [],
        categories: [],
        cart: new Map(), // productId -> quantity
        activeCategory: 'All',
        searchQuery: ''
    };

    // DOM Element References
    const searchInput = document.getElementById('searchInput');
    const clearSearchBtn = document.getElementById('clearSearchBtn');
    const categoryScroll = document.getElementById('categoryScroll');
    const productsGrid = document.getElementById('productsGrid');
    const catalogueTitle = document.getElementById('catalogueTitle');
    const productCountTag = document.getElementById('productCountTag');
    const cartItemsList = document.getElementById('cartItemsList');
    const cartItemCount = document.getElementById('cartItemCount');
    const navCartCount = document.getElementById('navCartCount');
    const cartSubtotal = document.getElementById('cartSubtotal');
    const generateRecBtn = document.getElementById('generateRecBtn');
    const recommendationsContainer = document.getElementById('recommendationsContainer');
    const navCartBtn = document.getElementById('navCartBtn');

    // Modal References
    const cartModalOverlay = document.getElementById('cartModalOverlay');
    const closeCartModalBtn = document.getElementById('closeCartModalBtn');
    const modalCartItemsList = document.getElementById('modalCartItemsList');
    const modalCartItemCount = document.getElementById('modalCartItemCount');
    const modalCartSubtotal = document.getElementById('modalCartSubtotal');
    const modalGenerateRecBtn = document.getElementById('modalGenerateRecBtn');

    // Initialize App
    async function init() {
        setupEventListeners();
        await fetchCategories();
        await fetchProducts();
    }

    // Event Listeners Setup
    function setupEventListeners() {
        let searchTimeout;
        searchInput.addEventListener('input', (e) => {
            clearTimeout(searchTimeout);
            const val = e.target.value.trim();
            if (val) {
                clearSearchBtn.classList.remove('hidden');
                state.activeCategory = 'All';
                updateCategoryPillsUI();
            } else {
                clearSearchBtn.classList.add('hidden');
            }
            searchTimeout = setTimeout(() => {
                state.searchQuery = val.toLowerCase();
                renderCatalogue();
            }, 100);
        });

        clearSearchBtn.addEventListener('click', () => {
            searchInput.value = '';
            state.searchQuery = '';
            clearSearchBtn.classList.add('hidden');
            renderCatalogue();
        });

        navCartBtn.addEventListener('click', () => {
            openCartModal();
        });

        closeCartModalBtn.addEventListener('click', () => {
            closeCartModal();
        });

        cartModalOverlay.addEventListener('click', (e) => {
            if (e.target === cartModalOverlay) {
                closeCartModal();
            }
        });
    }

    // Modal Controls
    function openCartModal() {
        renderModalCart();
        cartModalOverlay.classList.remove('hidden');
    }

    function closeCartModal() {
        cartModalOverlay.classList.add('hidden');
    }

    // Fetch Categories from API
    async function fetchCategories() {
        try {
            const res = await fetch('/api/categories');
            const data = await res.json();
            if (data.status === 'success') {
                state.categories = data.categories;
                renderCategoryRibbon();
            }
        } catch (err) {
            console.error('Failed to fetch categories:', err);
        }
    }

    // Render Category Ribbon
    function renderCategoryRibbon() {
        categoryScroll.innerHTML = '';
        state.categories.forEach(cat => {
            const btn = document.createElement('button');
            btn.className = `cat-pill ${cat.name === state.activeCategory ? 'active' : ''}`;
            btn.dataset.category = cat.name;
            btn.innerHTML = `${cat.emoji} ${cat.name} (${cat.count})`;
            btn.addEventListener('click', () => {
                if (state.searchQuery) {
                    searchInput.value = '';
                    state.searchQuery = '';
                    clearSearchBtn.classList.add('hidden');
                }
                state.activeCategory = cat.name;
                updateCategoryPillsUI();
                renderCatalogue();
            });
            categoryScroll.appendChild(btn);
        });
    }

    function updateCategoryPillsUI() {
        document.querySelectorAll('.cat-pill').forEach(btn => {
            if (btn.dataset.category === state.activeCategory) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
    }

    // Fetch Product Catalogue from API
    async function fetchProducts() {
        try {
            const res = await fetch('/api/products');
            const data = await res.json();
            if (data.status === 'success') {
                state.allProducts = data.products;
                renderCatalogue();
            }
        } catch (err) {
            console.error('Failed to fetch product catalogue:', err);
            productsGrid.innerHTML = `<div class="empty-state"><p>Failed to load catalogue from server.</p></div>`;
        }
    }

    // Filter & Render Catalogue Grid
    function renderCatalogue() {
        let filtered = state.allProducts;

        if (state.searchQuery) {
            const terms = state.searchQuery.split(' ').filter(t => t.length > 0);
            filtered = filtered.filter(p => {
                const targetText = `${p.product_name} ${p.brand} ${p.category}`.toLowerCase();
                return terms.every(term => targetText.includes(term));
            });
            catalogueTitle.textContent = `Search Results for "${state.searchQuery}"`;
        } else if (state.activeCategory !== 'All') {
            filtered = filtered.filter(p => p.category === state.activeCategory);
            catalogueTitle.textContent = state.activeCategory;
        } else {
            catalogueTitle.textContent = 'All Products';
        }

        productCountTag.textContent = `${filtered.length} items`;

        if (filtered.length === 0) {
            productsGrid.innerHTML = `
                <div class="empty-cart-state" style="grid-column: 1 / -1;">
                    <span class="empty-icon">🔍</span>
                    <p>No products found matching "${state.searchQuery}"</p>
                    <small>Try searching for Bread, Toothpaste, Diapers, Pasta or click 'All Products'.</small>
                </div>
            `;
            return;
        }

        productsGrid.innerHTML = '';
        filtered.forEach(p => {
            const isAdded = state.cart.has(p.product_id);
            const qty = state.cart.get(p.product_id) || 0;

            const card = document.createElement('div');
            card.className = 'product-card';
            card.innerHTML = `
                <div>
                    <div class="product-emoji-frame">
                        <span>${p.emoji || '🛒'}</span>
                    </div>
                    <span class="brand-tag">${escapeHtml(p.brand)}</span>
                    <h3 class="product-title">${escapeHtml(p.product_name)}</h3>
                    <div class="product-meta">
                        <span class="cat-badge">${escapeHtml(p.category)}</span>
                        <span class="rating-badge">★ ${p.rating}</span>
                    </div>
                </div>
                <div class="product-bottom-row">
                    <div class="price-block">
                        <span class="price-tag">₹${p.price}</span>
                        ${p.discount_percent > 0 ? `<span class="discount-badge">${p.discount_percent}% OFF</span>` : ''}
                    </div>
                    ${isAdded ? `
                        <div class="cart-item-controls">
                            <button class="qty-btn" onclick="window.updateCartQty(${p.product_id}, -1)">-</button>
                            <span class="qty-val">${qty}</span>
                            <button class="qty-btn" onclick="window.updateCartQty(${p.product_id}, 1)">+</button>
                        </div>
                    ` : `
                        <button class="btn-add" onclick="window.addToCart(${p.product_id})">+ ADD</button>
                    `}
                </div>
            `;
            productsGrid.appendChild(card);
        });
    }

    // Cart Management
    window.addToCart = function(productId) {
        const currentQty = state.cart.get(productId) || 0;
        state.cart.set(productId, currentQty + 1);
        updateCartUI();
    };

    window.updateCartQty = function(productId, delta) {
        if (!state.cart.has(productId)) return;
        const currentQty = state.cart.get(productId);
        const newQty = currentQty + delta;
        if (newQty <= 0) {
            state.cart.delete(productId);
        } else {
            state.cart.set(productId, newQty);
        }
        updateCartUI();
    };

    window.clearCart = function() {
        state.cart.clear();
        updateCartUI();
        resetRecommendationsUI();
    };

    // Update Cart Sidebar & Re-render Catalogue Add Buttons
    function updateCartUI() {
        const cartSize = state.cart.size;
        let totalItemsCount = 0;
        let subtotal = 0;

        cartItemsList.innerHTML = '';

        if (cartSize === 0) {
            cartItemsList.innerHTML = `
                <div class="empty-cart-state">
                    <span class="empty-icon">🛍️</span>
                    <p>Your cart is empty.</p>
                    <small>Add items from the catalogue or use a preset to generate AI recommendations!</small>
                </div>
            `;
            generateRecBtn.disabled = true;
        } else {
            generateRecBtn.disabled = false;
            
            state.cart.forEach((qty, pid) => {
                const prod = state.allProducts.find(p => p.product_id === pid);
                if (!prod) return;

                totalItemsCount += qty;
                subtotal += prod.price * qty;

                const row = document.createElement('div');
                row.className = 'cart-item-row';
                row.innerHTML = `
                    <div class="cart-item-info">
                        <span class="cart-item-emoji">${prod.emoji || '🛒'}</span>
                        <div class="cart-item-details">
                            <span class="cart-item-name">${escapeHtml(prod.product_name)}</span>
                            <span class="cart-item-price">₹${prod.price} × ${qty}</span>
                        </div>
                    </div>
                    <div class="cart-item-controls">
                        <button class="qty-btn" onclick="window.updateCartQty(${pid}, -1)">-</button>
                        <span class="qty-val">${qty}</span>
                        <button class="qty-btn" onclick="window.updateCartQty(${pid}, 1)">+</button>
                    </div>
                `;
                cartItemsList.appendChild(row);
            });
        }

        cartItemCount.textContent = totalItemsCount;
        navCartCount.textContent = `${totalItemsCount} ${totalItemsCount === 1 ? 'Item' : 'Items'}`;
        cartSubtotal.textContent = `₹${subtotal.toFixed(2)}`;

        if (!cartModalOverlay.classList.contains('hidden')) {
            renderModalCart();
        }

        renderCatalogue();
    }

    // Render Modal Cart Items
    function renderModalCart() {
        let totalItemsCount = 0;
        let subtotal = 0;
        modalCartItemsList.innerHTML = '';

        if (state.cart.size === 0) {
            modalCartItemsList.innerHTML = `
                <div class="empty-cart-state">
                    <span class="empty-icon">🛍️</span>
                    <p>Your cart is empty.</p>
                    <small>Add products from the main store to view cart preview.</small>
                </div>
            `;
            modalGenerateRecBtn.disabled = true;
        } else {
            modalGenerateRecBtn.disabled = false;
            state.cart.forEach((qty, pid) => {
                const prod = state.allProducts.find(p => p.product_id === pid);
                if (!prod) return;

                totalItemsCount += qty;
                subtotal += prod.price * qty;

                const row = document.createElement('div');
                row.className = 'cart-item-row';
                row.innerHTML = `
                    <div class="cart-item-info">
                        <span class="cart-item-emoji">${prod.emoji || '🛒'}</span>
                        <div class="cart-item-details">
                            <span class="cart-item-name">${escapeHtml(prod.product_name)}</span>
                            <span class="cart-item-price">₹${prod.price} × ${qty}</span>
                        </div>
                    </div>
                    <div class="cart-item-controls">
                        <button class="qty-btn" onclick="window.updateCartQty(${pid}, -1)">-</button>
                        <span class="qty-val">${qty}</span>
                        <button class="qty-btn" onclick="window.updateCartQty(${pid}, 1)">+</button>
                    </div>
                `;
                modalCartItemsList.appendChild(row);
            });
        }

        modalCartItemCount.textContent = totalItemsCount;
        modalCartSubtotal.textContent = `₹${subtotal.toFixed(2)}`;
    }

    window.fetchRecommendationsFromModal = function() {
        closeCartModal();
        window.fetchRecommendations();
    };

    // Reset Recommendations Container
    function resetRecommendationsUI() {
        recommendationsContainer.innerHTML = `
            <div class="rec-placeholder">
                <span class="placeholder-icon">🤖</span>
                <p>Select products in your cart and click <strong>"Generate Recommendations"</strong> to see AI-powered suggestions with confidence scores.</p>
            </div>
        `;
    }

    // Fetch Recommendations API
    window.fetchRecommendations = async function() {
        const selectedProductIds = Array.from(state.cart.keys());
        if (selectedProductIds.length === 0) return;

        recommendationsContainer.innerHTML = `
            <div class="skeleton-card"></div>
            <div class="skeleton-card"></div>
            <div class="skeleton-card"></div>
            <div class="skeleton-card"></div>
            <div class="skeleton-card"></div>
        `;

        try {
            const res = await fetch('/api/recommend', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ product_ids: selectedProductIds })
            });

            const data = await res.json();
            if (data.status === 'success' && data.recommendations) {
                renderRecommendations(data.recommendations);
            } else {
                recommendationsContainer.innerHTML = `<div class="rec-placeholder"><p>Could not calculate recommendations.</p></div>`;
            }
        } catch (err) {
            console.error('Error fetching recommendations:', err);
            recommendationsContainer.innerHTML = `<div class="rec-placeholder"><p>API Connection Error.</p></div>`;
        }
    };

    // Render Recommendation Cards with Confidence Visualizer
    function renderRecommendations(recommendations) {
        if (recommendations.length === 0) {
            recommendationsContainer.innerHTML = `
                <div class="rec-placeholder">
                    <p>No complementary products found for current cart items.</p>
                </div>
            `;
            return;
        }

        recommendationsContainer.innerHTML = '';
        recommendations.forEach((item, index) => {
            const card = document.createElement('div');
            card.className = 'rec-card';
            card.style.animationDelay = `${index * 0.1}s`;

            card.innerHTML = `
                <div class="rec-header-row">
                    <div class="rec-prod-info">
                        <span class="rec-emoji">${item.emoji || '🛒'}</span>
                        <div class="rec-title-block">
                            <span class="rec-name">${escapeHtml(item.product_name)}</span>
                            <span class="rec-meta">${escapeHtml(item.category)} • ${escapeHtml(item.brand)}</span>
                        </div>
                    </div>
                    <span class="rec-price">₹${item.price}</span>
                </div>

                <!-- Visual Confidence Indicator -->
                <div class="confidence-block">
                    <div class="confidence-header">
                        <span>Confidence Score</span>
                        <span class="conf-pill ${item.confidence_level}">${item.confidence_score}% Match</span>
                    </div>
                    <div class="progress-track">
                        <div class="progress-bar ${item.confidence_level}" style="width: 0%;"></div>
                    </div>
                </div>

                <button class="btn-rec-add" onclick="window.addToCart(${item.product_id})">+ Add Recommended Item</button>
            `;

            recommendationsContainer.appendChild(card);

            setTimeout(() => {
                const bar = card.querySelector('.progress-bar');
                if (bar) {
                    bar.style.width = `${item.confidence_score}%`;
                }
            }, 50 + index * 80);
        });
    }

    // Handlers for All 8 UI Presets
    window.applyPreset = function(presetType) {
        state.cart.clear();

        const findId = (kws) => {
            const found = state.allProducts.find(p => {
                const lname = p.product_name.toLowerCase();
                return kws.every(kw => lname.includes(kw.toLowerCase()));
            });
            return found ? found.product_id : null;
        };

        let targetQueries = [];
        if (presetType === 'pasta_meal') {
            targetQueries = [["penne", "pasta"], ["tomato", "sauce"]];
        } else if (presetType === 'baby_care') {
            targetQueries = [["diapers"]];
        } else if (presetType === 'toothpaste') {
            targetQueries = [["toothpaste"]];
        } else if (presetType === 'cross_category') {
            targetQueries = [["white", "bread"], ["white", "eggs"], ["cheese", "slices"]];
        } else if (presetType === 'indian_basket') {
            targetQueries = [["basmati", "rice"], ["toor", "dal"], ["sunflower", "oil"], ["salt"]];
        } else if (presetType === 'cleaning_basket') {
            targetQueries = [["floor", "cleaner"], ["bathroom", "cleaner"]];
        } else if (presetType === 'party_basket') {
            targetQueries = [["magic", "masala"], ["coca-cola"], ["dairy milk", "silk"]];
        } else if (presetType === 'healthy_basket') {
            targetQueries = [["rolled", "oats"], ["banana"], ["greek", "yogurt"]];
        }

        targetQueries.forEach(kwArray => {
            const id = findId(kwArray);
            if (id) {
                state.cart.set(id, 1);
            }
        });

        updateCartUI();
        
        setTimeout(() => {
            window.fetchRecommendations();
        }, 200);
    };

    function escapeHtml(str) {
        if (!str) return '';
        return str.replace(/[&<>"']/g, function(m) {
            return {
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                '"': '&quot;',
                "'": '&#039;'
            }[m];
        });
    }

    init();
});
