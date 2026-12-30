// Knowledge Base Page
let showFeaturedOnly = false;
let categories = [];

document.addEventListener('DOMContentLoaded', async () => {
    await loadCategories();
    await loadArticles();
    
    // Set language filter to user's preference
    const userLang = localStorage.getItem('selectedLanguage') || 'en';
    const langFilter = document.getElementById('languageFilter');
    if (langFilter) {
        langFilter.value = userLang;
    }
    
    // Add enter key support for search
    document.getElementById('cropSearch').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            searchCrop();
        }
    });
});

async function loadCategories() {
    try {
        const data = await api.getKnowledgeCategories();
        categories = data.categories || [];
        const categoryFilter = document.getElementById('categoryFilter');
        
        categories.forEach(category => {
            const option = document.createElement('option');
            option.value = category;
            option.textContent = category.charAt(0).toUpperCase() + category.slice(1);
            categoryFilter.appendChild(option);
        });
    } catch (error) {
        console.error('Failed to load categories:', error);
    }
}

async function loadArticles() {
    try {
        const category = document.getElementById('categoryFilter').value;
        const articles = await api.getKnowledgeArticles(category || null, showFeaturedOnly);
        displayArticles(articles);
    } catch (error) {
        console.error('Failed to load articles:', error);
        showToast('Failed to load articles', 'error');
    }
}

function displayArticles(articles) {
    const articlesList = document.getElementById('articlesList');
    if (!articles || articles.length === 0) {
        articlesList.innerHTML = '<p>No articles found.</p>';
        return;
    }

    articlesList.innerHTML = articles.map(article => {
        const date = new Date(article.created_at);
        return `
            <div class="article-card" onclick="viewArticle(${article.id})">
                ${article.is_featured ? '<span class="featured-badge">⭐ Featured</span>' : ''}
                <h3>${article.title}</h3>
                <div class="article-meta">
                    ${article.category ? `<span class="article-category">${article.category}</span>` : ''}
                    <span class="article-date">${date.toLocaleDateString()}</span>
                    <span class="article-views">👁️ ${article.views} views</span>
                </div>
                <p class="article-preview">${article.content.substring(0, 200)}${article.content.length > 200 ? '...' : ''}</p>
                <button class="btn btn-primary btn-small">Read More →</button>
            </div>
        `;
    }).join('');
}

async function viewArticle(articleId) {
    try {
        const article = await api.getKnowledgeArticle(articleId);
        displayArticleDetail(article);
        document.getElementById('articleModal').style.display = 'block';
        // Reload list to update view count
        await loadArticles();
    } catch (error) {
        console.error('Failed to load article:', error);
        showToast('Failed to load article', 'error');
    }
}

function displayArticleDetail(article) {
    const articleDetail = document.getElementById('articleDetail');
    const date = new Date(article.created_at);
    
    articleDetail.innerHTML = `
        <div class="article-detail">
            <div class="article-detail-header">
                ${article.is_featured ? '<span class="featured-badge">⭐ Featured</span>' : ''}
                <h2>${article.title}</h2>
                <div class="article-meta">
                    ${article.category ? `<span class="article-category">${article.category}</span>` : ''}
                    ${article.author ? `<span>By ${article.author}</span>` : ''}
                    <span>•</span>
                    <span>${date.toLocaleDateString()}</span>
                    <span>•</span>
                    <span>👁️ ${article.views} views</span>
                </div>
            </div>
            <div class="article-detail-content">
                ${article.content.split('\n').map(p => `<p>${p}</p>`).join('')}
            </div>
        </div>
    `;
}

function toggleFeatured() {
    showFeaturedOnly = !showFeaturedOnly;
    document.getElementById('featuredBtn').textContent = showFeaturedOnly ? 'Show All' : 'Show Featured';
    loadArticles();
}

function closeArticleModal() {
    document.getElementById('articleModal').style.display = 'none';
}

window.onclick = function(event) {
    const modal = document.getElementById('articleModal');
    if (event.target == modal) {
        closeArticleModal();
    }
}

async function searchCrop() {
    const cropName = document.getElementById('cropSearch').value.trim();
    let lang = document.getElementById('languageFilter').value;
    
    // Get user's preferred language from localStorage if not explicitly selected
    if (!lang || lang === 'auto') {
        const userLang = localStorage.getItem('selectedLanguage') || 'en';
        lang = userLang;
        document.getElementById('languageFilter').value = lang;
    }
    
    if (!cropName) {
        showToast('Please enter a crop name', 'warning');
        return;
    }
    
    try {
        showLoading('Fetching comprehensive information from Wikipedia...');
        const article = await api.getCropArticle(cropName, lang);
        displayArticleDetail(article);
        document.getElementById('articleModal').style.display = 'block';
        showToast(`Full article loaded from Wikipedia (${lang === 'hi' ? 'हिंदी' : 'English'})!`, 'success');
    } catch (error) {
        console.error('Failed to fetch crop article:', error);
        showToast(error.message || 'Failed to fetch article from Wikipedia', 'error');
    } finally {
        hideLoading();
    }
}

