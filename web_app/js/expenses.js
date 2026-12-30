// Expenses Page
let fields = [];

document.addEventListener('DOMContentLoaded', async () => {
    await loadFields();
    await loadExpenses();
    await loadExpenseSummary();
    
    document.getElementById('addExpenseBtn').addEventListener('click', () => {
        document.getElementById('expenseModal').style.display = 'block';
        document.getElementById('expenseDate').value = new Date().toISOString().split('T')[0];
    });
    
    document.getElementById('expenseForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await saveExpense();
    });
});

async function loadFields() {
    try {
        fields = await api.getFields();
        const fieldSelect = document.getElementById('expenseFieldId');
        const fieldFilter = document.getElementById('expenseFieldFilter');
        
        // Clear existing options (except first)
        while (fieldSelect.children.length > 1) fieldSelect.removeChild(fieldSelect.lastChild);
        while (fieldFilter.children.length > 1) fieldFilter.removeChild(fieldFilter.lastChild);
        
        if (fields && fields.length > 0) {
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
        } else {
            // No fields - add message and link
            const noFieldMsg = document.createElement('option');
            noFieldMsg.value = '';
            noFieldMsg.textContent = 'No fields - Click to add field';
            noFieldMsg.disabled = true;
            fieldSelect.appendChild(noFieldMsg);
        }
    } catch (error) {
        console.error('Failed to load fields:', error);
        // Show message if fields fail to load
        const expensesList = document.getElementById('expensesList');
        if (expensesList) {
            expensesList.innerHTML = `
                <div class="empty-state">
                    <p>Unable to load fields. Expenses can still be added without a field.</p>
                    <a href="fields.html" class="btn btn-primary">Go to Fields Page</a>
                </div>
            `;
        }
    }
}

async function loadExpenses(fieldId = null, category = null) {
    try {
        const expenses = await api.getExpenses(fieldId, category);
        displayExpenses(expenses);
    } catch (error) {
        console.error('Failed to load expenses:', error);
        showToast('Failed to load expenses', 'error');
    }
}

async function loadExpenseSummary() {
    try {
        const summary = await api.getExpenseSummary(6);
        displayExpenseSummary(summary);
    } catch (error) {
        console.error('Failed to load summary:', error);
    }
}

function displayExpenseSummary(summary) {
    const summaryDiv = document.getElementById('expenseSummary');
    summaryDiv.innerHTML = `
        <div class="stat-card">
            <div class="stat-icon">💸</div>
            <div class="stat-content">
                <div class="stat-value">₹${(summary.total || 0).toLocaleString('en-IN')}</div>
                <div class="stat-label">Total Expenses (6 months)</div>
            </div>
        </div>
    `;
}

function displayExpenses(expenses) {
    const expensesList = document.getElementById('expensesList');
    if (!expenses || expenses.length === 0) {
        expensesList.innerHTML = `
            <div class="empty-state">
                <div class="empty-icon">💸</div>
                <h3>No Expenses Yet</h3>
                <p>Start tracking your farming expenses to better manage your budget.</p>
                <button class="btn btn-primary" onclick="document.getElementById('addExpenseBtn').click()">Add Your First Expense</button>
            </div>
        `;
        return;
    }

    expensesList.innerHTML = expenses.map(expense => {
        const date = new Date(expense.date);
        const categoryColors = {
            seeds: '#4CAF50',
            fertilizer: '#2196F3',
            labor: '#FF9800',
            equipment: '#9C27B0',
            irrigation: '#00BCD4',
            pesticides: '#F44336',
            other: '#757575'
        };
        
        return `
            <div class="expense-card">
                <div class="expense-header">
                    <div>
                        <h3>${expense.description}</h3>
                        <span class="expense-category" style="background: ${categoryColors[expense.category] || '#757575'}">
                            ${expense.category}
                        </span>
                    </div>
                    <div class="expense-amount">₹${expense.amount.toLocaleString('en-IN')}</div>
                </div>
                <div class="expense-details">
                    <div class="detail-item">
                        <span class="detail-label">Date:</span>
                        <span class="detail-value">${date.toLocaleDateString()}</span>
                    </div>
                    <div class="detail-item">
                        <span class="detail-label">Payment:</span>
                        <span class="detail-value">${expense.payment_method || 'N/A'}</span>
                    </div>
                    ${expense.field_id ? `
                        <div class="detail-item">
                            <span class="detail-label">Field:</span>
                            <span class="detail-value">${getFieldName(expense.field_id)}</span>
                        </div>
                    ` : ''}
                </div>
            </div>
        `;
    }).join('');
}

function getFieldName(fieldId) {
    const field = fields.find(f => f.id === fieldId);
    return field ? field.name : 'Unknown';
}

async function saveExpense() {
    try {
        const expenseData = {
            field_id: document.getElementById('expenseFieldId').value ? parseInt(document.getElementById('expenseFieldId').value) : null,
            category: document.getElementById('expenseCategory').value,
            description: document.getElementById('expenseDescription').value,
            amount: parseFloat(document.getElementById('expenseAmount').value),
            date: new Date(document.getElementById('expenseDate').value).toISOString(),
            payment_method: document.getElementById('expensePaymentMethod').value
        };

        await api.createExpense(expenseData);
        showToast('Expense saved successfully', 'success');
        closeExpenseModal();
        await loadExpenses();
        await loadExpenseSummary();
    } catch (error) {
        console.error('Failed to save expense:', error);
        showToast('Failed to save expense: ' + error.message, 'error');
    }
}

function closeExpenseModal() {
    document.getElementById('expenseModal').style.display = 'none';
    document.getElementById('expenseForm').reset();
}

function applyExpenseFilters() {
    const fieldId = document.getElementById('expenseFieldFilter').value;
    const category = document.getElementById('expenseCategoryFilter').value;
    loadExpenses(fieldId || null, category || null);
}

window.onclick = function(event) {
    const modal = document.getElementById('expenseModal');
    if (event.target == modal) {
        closeExpenseModal();
    }
}

