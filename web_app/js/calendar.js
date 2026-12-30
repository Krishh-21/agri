// Calendar Page
let fields = [];

document.addEventListener('DOMContentLoaded', async () => {
    await loadFields();
    await loadUpcomingTasks();
    await loadAllTasks();
    
    document.getElementById('addTaskBtn').addEventListener('click', () => {
        document.getElementById('taskModal').style.display = 'block';
    });
    
    document.getElementById('taskForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await saveTask();
    });
});

async function loadFields() {
    try {
        fields = await api.getFields();
        const fieldSelect = document.getElementById('taskFieldId');
        const fieldFilter = document.getElementById('taskFieldFilter');
        
        fields.forEach(field => {
            const option1 = document.createElement('option');
            option1.value = field.id;
            option1.textContent = field.name;
            fieldSelect.appendChild(option1);
            
            const option2 = document.createElement('option');
            option2.value = field.id;
            option2.textContent = field.name;
            fieldFilter.appendChild(option2);
        });
    } catch (error) {
        console.error('Failed to load fields:', error);
    }
}

async function loadUpcomingTasks() {
    try {
        const tasks = await api.getUpcomingTasks(7);
        displayTasks(tasks, 'upcomingTasks');
    } catch (error) {
        console.error('Failed to load upcoming tasks:', error);
    }
}

async function loadAllTasks(fieldId = null, activityType = null) {
    try {
        const tasks = await api.getCalendarTasks(fieldId, activityType);
        displayTasks(tasks, 'allTasks');
    } catch (error) {
        console.error('Failed to load tasks:', error);
    }
}

function displayTasks(tasks, containerId) {
    const container = document.getElementById(containerId);
    if (!tasks || tasks.length === 0) {
        container.innerHTML = '<p>No tasks found.</p>';
        return;
    }

    container.innerHTML = tasks.map(task => {
        const scheduledDate = new Date(task.scheduled_date);
        const isOverdue = !task.is_completed && scheduledDate < new Date();
        const activityIcons = {
            planting: '🌱',
            fertilizing: '🧪',
            irrigation: '💧',
            harvesting: '🌾',
            pest_control: '🐛',
            other: '📝'
        };
        
        return `
            <div class="task-card ${task.is_completed ? 'completed' : ''} ${isOverdue ? 'overdue' : ''}">
                <div class="task-header">
                    <div class="task-icon">${activityIcons[task.activity_type] || '📝'}</div>
                    <div class="task-info">
                        <h3>${task.activity_type.charAt(0).toUpperCase() + task.activity_type.slice(1).replace('_', ' ')}</h3>
                        <p class="task-crop">${task.crop_name} - ${getFieldName(task.field_id)}</p>
                    </div>
                    ${task.is_completed ? 
                        '<span class="task-badge completed-badge">✓ Completed</span>' :
                        isOverdue ? '<span class="task-badge overdue-badge">⚠ Overdue</span>' :
                        '<span class="task-badge pending-badge">Pending</span>'
                    }
                </div>
                <div class="task-details">
                    <div class="detail-item">
                        <span class="detail-label">Scheduled:</span>
                        <span class="detail-value">${scheduledDate.toLocaleString()}</span>
                    </div>
                    ${task.notes ? `<div class="task-notes">${task.notes}</div>` : ''}
                </div>
                ${!task.is_completed ? `
                    <div class="task-actions">
                        <button class="btn btn-success btn-small" onclick="completeTask(${task.id})">
                            Mark Complete
                        </button>
                    </div>
                ` : ''}
            </div>
        `;
    }).join('');
}

function getFieldName(fieldId) {
    const field = fields.find(f => f.id === fieldId);
    return field ? field.name : 'Unknown';
}

async function saveTask() {
    try {
        const taskData = {
            field_id: parseInt(document.getElementById('taskFieldId').value),
            crop_name: document.getElementById('taskCropName').value,
            activity_type: document.getElementById('taskActivityType').value,
            scheduled_date: new Date(document.getElementById('taskScheduledDate').value).toISOString(),
            reminder_days: parseInt(document.getElementById('taskReminderDays').value) || 7,
            notes: document.getElementById('taskNotes').value || null
        };

        await api.createCalendarTask(taskData);
        showToast('Task saved successfully', 'success');
        closeTaskModal();
        await loadUpcomingTasks();
        await loadAllTasks();
    } catch (error) {
        console.error('Failed to save task:', error);
        showToast('Failed to save task: ' + error.message, 'error');
    }
}

async function completeTask(taskId) {
    try {
        await api.completeTask(taskId);
        showToast('Task marked as completed', 'success');
        await loadUpcomingTasks();
        await loadAllTasks();
    } catch (error) {
        console.error('Failed to complete task:', error);
        showToast('Failed to complete task', 'error');
    }
}

function closeTaskModal() {
    document.getElementById('taskModal').style.display = 'none';
    document.getElementById('taskForm').reset();
}

function applyTaskFilters() {
    const fieldId = document.getElementById('taskFieldFilter').value;
    const activityType = document.getElementById('taskActivityFilter').value;
    loadAllTasks(fieldId || null, activityType || null);
}

window.onclick = function(event) {
    const modal = document.getElementById('taskModal');
    if (event.target == modal) {
        closeTaskModal();
    }
}

