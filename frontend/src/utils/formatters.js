/**
 * Formatting and UI badge helpers used across TaskFlow views and components.
 * Keeping pure formatting functions in `src/utils/` avoids duplicating logic.
 */

export function formatDate(dateString) {
  if (!dateString) return 'No due date';
  // Parse YYYY-MM-DD safely in local calendar context
  const parts = dateString.split('-');
  if (parts.length === 3 && !dateString.includes('T')) {
    const [year, month, day] = parts.map(Number);
    const localDate = new Date(year, month - 1, day);
    return localDate.toLocaleDateString(undefined, {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
    });
  }
  const date = new Date(dateString);
  if (Number.isNaN(date.getTime())) return dateString;
  return date.toLocaleDateString(undefined, {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  });
}

export function formatDateTime(isoString) {
  if (!isoString) return '—';
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) return isoString;
  return date.toLocaleString(undefined, {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

export function isTaskOverdue(task) {
  if (!task || !task.due_date || task.status === 'completed') {
    return false;
  }
  const today = new Date();
  const todayIso = [
    today.getFullYear(),
    String(today.getMonth() + 1).padStart(2, '0'),
    String(today.getDate()).padStart(2, '0'),
  ].join('-');

  return task.due_date < todayIso;
}

export function getPriorityBadgeClass(priority) {
  const classes = {
    high: 'badge-priority-high',
    medium: 'badge-priority-medium',
    low: 'badge-priority-low',
  };
  return classes[priority] || 'badge-status-pending';
}

export function getStatusBadgeClass(status) {
  return status === 'completed' ? 'badge-status-completed' : 'badge-status-pending';
}

export function capitalizeLabel(value) {
  if (!value) return '';
  return value.charAt(0).toUpperCase() + value.slice(1);
}
