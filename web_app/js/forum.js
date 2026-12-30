// Forum Page
document.addEventListener('DOMContentLoaded', async () => {
    await loadForumPosts();
    
    document.getElementById('newPostBtn').addEventListener('click', () => {
        document.getElementById('postModal').style.display = 'block';
    });
    
    document.getElementById('postForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await createPost();
    });
});

async function loadForumPosts() {
    try {
        const category = document.getElementById('forumCategoryFilter').value;
        const cropName = document.getElementById('forumCropFilter').value;
        const posts = await api.getForumPosts(category || null, cropName || null);
        displayPosts(posts);
    } catch (error) {
        console.error('Failed to load posts:', error);
        showToast('Failed to load forum posts', 'error');
    }
}

function displayPosts(posts) {
    const postsList = document.getElementById('postsList');
    if (!posts || posts.length === 0) {
        postsList.innerHTML = '<p>No posts found. Be the first to post!</p>';
        return;
    }

    postsList.innerHTML = posts.map(post => {
        const date = new Date(post.created_at);
        return `
            <div class="forum-post-card" onclick="viewPost(${post.id})">
                <div class="post-header">
                    <div>
                        <h3>${post.title}</h3>
                        <div class="post-meta">
                            <span>By ${post.username}</span>
                            <span>•</span>
                            <span>${date.toLocaleDateString()}</span>
                            ${post.category ? `<span>•</span><span class="post-category">${post.category}</span>` : ''}
                        </div>
                    </div>
                    ${post.is_pinned ? '<span class="pin-badge">📌 Pinned</span>' : ''}
                </div>
                <p class="post-content-preview">${post.content.substring(0, 200)}${post.content.length > 200 ? '...' : ''}</p>
                <div class="post-footer">
                    <div class="post-stats">
                        <span>👍 ${post.upvotes}</span>
                        <span>💬 ${post.comment_count}</span>
                        <span>👁️ ${post.views}</span>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

async function viewPost(postId) {
    try {
        const post = await api.getForumPost(postId);
        const comments = await api.getForumComments(postId);
        displayPostDetail(post, comments);
        document.getElementById('postDetailModal').style.display = 'block';
    } catch (error) {
        console.error('Failed to load post:', error);
        showToast('Failed to load post', 'error');
    }
}

function displayPostDetail(post, comments) {
    const postDetail = document.getElementById('postDetail');
    const date = new Date(post.created_at);
    
    postDetail.innerHTML = `
        <div class="post-detail">
            <div class="post-detail-header">
                <h2>${post.title}</h2>
                <div class="post-meta">
                    <span>By ${post.username}</span>
                    <span>•</span>
                    <span>${date.toLocaleDateString()}</span>
                </div>
            </div>
            <div class="post-detail-content">
                ${post.content.split('\n').map(p => `<p>${p}</p>`).join('')}
            </div>
            <div class="post-detail-actions">
                <button class="btn btn-primary" onclick="upvotePost(${post.id})">
                    👍 Upvote (${post.upvotes})
                </button>
            </div>
            <div class="comments-section">
                <h3>Comments (${comments.length})</h3>
                <div id="commentsList" class="comments-list">
                    ${comments.map(comment => {
                        const commentDate = new Date(comment.created_at);
                        return `
                            <div class="comment-item">
                                <div class="comment-header">
                                    <strong>${comment.username}</strong>
                                    <span class="comment-date">${commentDate.toLocaleDateString()}</span>
                                </div>
                                <p class="comment-content">${comment.content}</p>
                            </div>
                        `;
                    }).join('')}
                </div>
                <div class="add-comment">
                    <textarea id="newComment" class="form-control" rows="3" placeholder="Add a comment..."></textarea>
                    <button class="btn btn-primary" onclick="addComment(${post.id})">Post Comment</button>
                </div>
            </div>
        </div>
    `;
}

async function upvotePost(postId) {
    try {
        await api.upvotePost(postId);
        showToast('Post upvoted!', 'success');
        await loadForumPosts();
        // Refresh post detail if open
        if (document.getElementById('postDetailModal').style.display === 'block') {
            const post = await api.getForumPost(postId);
            const comments = await api.getForumComments(postId);
            displayPostDetail(post, comments);
        }
    } catch (error) {
        console.error('Failed to upvote:', error);
    }
}

async function addComment(postId) {
    const content = document.getElementById('newComment').value;
    if (!content.trim()) {
        showToast('Please enter a comment', 'warning');
        return;
    }
    
    try {
        await api.createForumComment(postId, { content });
        showToast('Comment posted!', 'success');
        document.getElementById('newComment').value = '';
        const post = await api.getForumPost(postId);
        const comments = await api.getForumComments(postId);
        displayPostDetail(post, comments);
    } catch (error) {
        console.error('Failed to add comment:', error);
        showToast('Failed to post comment', 'error');
    }
}

async function createPost() {
    try {
        const postData = {
            title: document.getElementById('postTitle').value,
            content: document.getElementById('postContent').value,
            category: document.getElementById('postCategory').value || null,
            crop_name: document.getElementById('postCropName').value || null,
            region: document.getElementById('postRegion').value || null
        };

        await api.createForumPost(postData);
        showToast('Post created successfully!', 'success');
        closePostModal();
        await loadForumPosts();
    } catch (error) {
        console.error('Failed to create post:', error);
        showToast('Failed to create post: ' + error.message, 'error');
    }
}

function closePostModal() {
    document.getElementById('postModal').style.display = 'none';
    document.getElementById('postForm').reset();
}

function closePostDetailModal() {
    document.getElementById('postDetailModal').style.display = 'none';
}

window.onclick = function(event) {
    const postModal = document.getElementById('postModal');
    const postDetailModal = document.getElementById('postDetailModal');
    if (event.target == postModal) {
        closePostModal();
    }
    if (event.target == postDetailModal) {
        closePostDetailModal();
    }
}

