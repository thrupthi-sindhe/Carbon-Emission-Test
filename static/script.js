console.log("Carbon Tracker Loaded");

// Dropdown toggle behavior for action menus
document.addEventListener('click', function(e) {
	// Toggle dropdown when clicking toggle button
	const toggle = e.target.closest('.dropdown-toggle');
	if (toggle) {
		const wrapper = toggle.closest('.action-dropdown');
		const isOpen = wrapper.classList.contains('open');
		// Close any open dropdowns first
		document.querySelectorAll('.action-dropdown.open').forEach(d => d.classList.remove('open'));
		if (!isOpen) wrapper.classList.add('open');
		return;
	}

	// Handle delete clicks inside dropdowns — show custom modal
	const del = e.target.closest('.delete-item');
	if (del) {
		e.preventDefault();
		// Determine target id: element data-id OR selected user
		let id = del.getAttribute('data-id');
		const select = document.getElementById('action-target');
		const selectedName = select && select.value ? select.value : null;
		if ((!id || id === 'None') && selectedName) {
			id = findIdByName(selectedName);
		}
		const targetName = del.getAttribute('data-name') || selectedName || '';
		const displayName = targetName ? ` "${targetName}"` : '';
		if (!id) {
			alert('Could not determine target record to delete.');
			return;
		}
		showConfirmModal('Delete record', `Are you sure you want to delete${displayName} permanently?`, function() {
			window.location.href = '/delete/' + id;
		});
		return;
	}

	// Handle update/view items when user selected for actions
	const update = e.target.closest('.update-item');
	if (update) {
		e.preventDefault();
		let id = update.getAttribute('data-id');
		const select = document.getElementById('action-target');
		if ((!id || id === 'None') && select && select.value) {
			id = findIdByName(select.value);
		}
		if (!id) { alert('Could not find record to update.'); return; }
		window.location.href = '/edit/' + id;
		return;
	}

	const view = e.target.closest('.view-item');
	if (view) {
		e.preventDefault();
		let id = view.getAttribute('data-id');
		const select = document.getElementById('action-target');
		if ((!id || id === 'None') && select && select.value) {
			id = findIdByName(select.value);
		}
		if (!id) { alert('Could not find record to view.'); return; }
		window.location.href = '/details/' + id;
		return;
	}

	// Close dropdowns when clicking outside
	if (!e.target.closest('.action-dropdown')) {
		document.querySelectorAll('.action-dropdown.open').forEach(d => d.classList.remove('open'));
	}
});

// Optional: keyboard shortcuts for actions (V=View, U=Update, Del=Delete, B=Back)
document.addEventListener('keydown', function(e) {
	const activeRow = document.activeElement.closest && document.activeElement.closest('tr');
	if (!activeRow) return;
	const idCell = activeRow.querySelector('td');
	if (!idCell) return;
	// Not implementing complex keyboard navigation — reserved for future enhancement
});

// Find first row id by matching data-name exactly
function findIdByName(name) {
	if (!name) return null;
	const rows = document.querySelectorAll('.data-table tbody tr[data-name]');
	for (const r of rows) {
		if ((r.getAttribute('data-name') || '').trim() === name.trim()) return r.getAttribute('data-id');
	}
	return null;
}

// Reusable confirm modal
function showConfirmModal(title, message, onConfirm) {
	// Create elements
	const backdrop = document.createElement('div');
	backdrop.className = 'modal-backdrop';

	const modal = document.createElement('div');
	modal.className = 'confirm-modal';

	const h3 = document.createElement('h3');
	h3.textContent = title;

	const p = document.createElement('p');
	p.textContent = message;

	const actions = document.createElement('div');
	actions.className = 'confirm-actions';

	const cancelBtn = document.createElement('button');
	cancelBtn.className = 'confirm-btn cancel';
	cancelBtn.textContent = 'Cancel';

	const confirmBtn = document.createElement('button');
	confirmBtn.className = 'confirm-btn confirm';
	confirmBtn.textContent = 'Delete';

	actions.appendChild(cancelBtn);
	actions.appendChild(confirmBtn);

	modal.appendChild(h3);
	modal.appendChild(p);
	modal.appendChild(actions);
	backdrop.appendChild(modal);
	document.body.appendChild(backdrop);

	// Focus
	confirmBtn.focus();

	function cleanup() {
		document.body.removeChild(backdrop);
		document.removeEventListener('keydown', onKey);
	}

	function onKey(ev) {
		if (ev.key === 'Escape') cleanup();
	}

	document.addEventListener('keydown', onKey);

	cancelBtn.addEventListener('click', function() { cleanup(); });
	backdrop.addEventListener('click', function(evt) {
		if (evt.target === backdrop) cleanup();
	});
	confirmBtn.addEventListener('click', function() {
		try { onConfirm(); } finally { cleanup(); }
	});
}