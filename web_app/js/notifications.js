// Notifications Page
let showUnreadOnly = false;

document.addEventListener('DOMContentLoaded', async () => {
    await loadNotifications();
    await updateUnreadCount();
    
    // Auto-refresh every 30 seconds
    setInterval(async () => {
        await loadNotifications();
        await updateUnreadCount();
    }, 30000);
});

async function loadNotifications() {
    try {
        const notifications = await api.getNotifications(showUnreadOnly);
        displayNotifications(notifications);
    } catch (error) {
        console.error('Failed to load notifications:', error);
        showToast('Failed to load notifications', 'error');
    }
}

async function updateUnreadCount() {
    try {
        const count = await api.getUnreadCount();
        const unreadBadge = document.getElementById('unreadBadge');
        const unreadCount = document.getElementById('unreadCount');
        
        if (count.unread_count > 0) {
            unreadBadge.style.display = 'block';
            unreadCount.textContent = count.unread_count;
        } else {
            unreadBadge.style.display = 'none';
        }
    } catch (error) {
        console.error('Failed to get unread count:', error);
    }
}

function displayNotifications(notifications) {
    const notificationsList = document.getElementById('notificationsList');
    if (!notifications || notifications.length === 0) {
        notificationsList.innerHTML = '<p>No notifications found.</p>';
        return;
    }

    notificationsList.innerHTML = notifications.map(notification => {
        const date = new Date(notification.created_at);
        const typeIcons = {
            alert: '⚠️',
            reminder: '📅',
            update: '📢',
            success: '✅',
            info: 'ℹ️'
        };
        
        return `
            <div class="notification-card ${notification.is_read ? 'read' : 'unread'}" onclick="markRead(${notification.id})">
                <div class="notification-icon">${typeIcons[notification.type] || '🔔'}</div>
                <div class="notification-content">
                    <div class="notification-header">
                        <h3>${notification.title}</h3>
                        <span class="notification-date">${date.toLocaleString()}</span>
                    </div>
                    <p class="notification-message">${notification.message}</p>
                    ${notification.link ? `<a href="${notification.link}" class="notification-link">View Details →</a>` : ''}
                </div>
                ${!notification.is_read ? '<span class="unread-dot"></span>' : ''}
            </div>
        `;
    }).join('');
}

async function markRead(notificationId) {
    try {
        await api.markNotificationRead(notificationId);
        await loadNotifications();
        await updateUnreadCount();
    } catch (error) {
        console.error('Failed to mark notification as read:', error);
    }
}

async function markAllRead() {
    try {
        await api.markAllNotificationsRead();
        showToast('All notifications marked as read', 'success');
        await loadNotifications();
        await updateUnreadCount();
    } catch (error) {
        console.error('Failed to mark all as read:', error);
        showToast('Failed to mark all as read', 'error');
    }
}

function toggleFilter() {
    showUnreadOnly = !showUnreadOnly;
    document.getElementById('filterBtn').textContent = showUnreadOnly ? 'Show All' : 'Show Unread Only';
    loadNotifications();
}

