// static/js/main.js
class SmartTimetableUI {
    constructor() {
        this.init();
    }

    init() {
        this.setupTheme();
        this.setupParticles();
        this.setupNotifications();
        this.setupContextMenu();
        this.setupLiveSearch();
        this.setupDragAndDrop();
        this.setupAnimations();
        this.setupRealTimeUpdates();
    }

    setupTheme() {
        const themeToggle = document.getElementById('theme-toggle');
        const savedTheme = localStorage.getItem('theme') || 'light';
        
        document.documentElement.setAttribute('data-theme', savedTheme);
        
        themeToggle?.addEventListener('click', () => {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            // Remove existing theme notifications to prevent spam
            const existingNotifs = document.querySelectorAll('.notification');
            existingNotifs.forEach(n => {
                if (n.textContent.includes('Switched to')) n.remove();
            });
            
            this.showNotification(`Switched to ${newTheme} mode`, 'info');
        });
    }

    setupParticles() {
        if (typeof particlesJS !== 'undefined') {
            particlesJS('particles-js', {
                particles: {
                    number: { value: 80, density: { enable: true, value_area: 800 } },
                    color: { value: '#667eea' },
                    shape: { type: 'circle' },
                    opacity: { value: 0.5, random: true },
                    size: { value: 3, random: true },
                    line_linked: {
                        enable: true,
                        distance: 150,
                        color: '#667eea',
                        opacity: 0.4,
                        width: 1
                    },
                    move: {
                        enable: true,
                        speed: 2,
                        direction: 'none',
                        random: false,
                        straight: false,
                        out_mode: 'out',
                        bounce: false
                    }
                },
                interactivity: {
                    detect_on: 'canvas',
                    events: {
                        onhover: { enable: true, mode: 'repulse' },
                        onclick: { enable: true, mode: 'push' }
                    }
                }
            });
        }
    }

    setupNotifications() {
        this.notificationContainer = document.getElementById('notification-container');
        if (!this.notificationContainer) {
            this.notificationContainer = document.createElement('div');
            this.notificationContainer.id = 'notification-container';
            this.notificationContainer.className = 'notification-container';
            document.body.appendChild(this.notificationContainer);
        }
    }

    showNotification(message, type = 'info', duration = 5000) {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-icon">
                <i class="fas fa-${this.getNotificationIcon(type)}"></i>
            </div>
            <div class="notification-content">${message}</div>
            <button class="notification-close"><i class="fas fa-times"></i></button>
        `;

        this.notificationContainer.appendChild(notification);

        // Auto remove
        setTimeout(() => {
            notification.classList.add('fade-out');
            setTimeout(() => notification.remove(), 300);
        }, duration);

        // Close button
        notification.querySelector('.notification-close').addEventListener('click', () => {
            notification.classList.add('fade-out');
            setTimeout(() => notification.remove(), 300);
        });
    }

    getNotificationIcon(type) {
        const icons = {
            success: 'check-circle',
            error: 'exclamation-circle',
            warning: 'exclamation-triangle',
            info: 'info-circle'
        };
        return icons[type] || 'info-circle';
    }

    setupContextMenu() {
        document.addEventListener('contextmenu', (e) => {
            e.preventDefault();
            
            const menu = document.createElement('div');
            menu.className = 'context-menu';
            menu.style.left = `${e.pageX}px`;
            menu.style.top = `${e.pageY}px`;
            
            menu.innerHTML = `
                <div class="context-menu-item" data-action="copy"><i class="fas fa-copy"></i> Copy</div>
                <div class="context-menu-item" data-action="edit"><i class="fas fa-edit"></i> Edit</div>
                <div class="context-menu-divider"></div>
                <div class="context-menu-item" data-action="delete"><i class="fas fa-trash"></i> Delete</div>
            `;
            
            document.body.appendChild(menu);
            menu.classList.add('show');
            
            // Close on click elsewhere
            setTimeout(() => {
                const closeMenu = () => {
                    menu.classList.remove('show');
                    setTimeout(() => menu.remove(), 300);
                    document.removeEventListener('click', closeMenu);
                };
                document.addEventListener('click', closeMenu);
            }, 0);
        });
    }

    setupLiveSearch() {
        const searchInputs = document.querySelectorAll('.live-search');
        searchInputs.forEach(input => {
            let timeout;
            input.addEventListener('input', (e) => {
                clearTimeout(timeout);
                timeout = setTimeout(() => {
                    this.performSearch(e.target.value, input.dataset.searchType);
                }, 300);
            });
        });
    }

    performSearch(query, type) {
        // Debounced search implementation
        if (!query.trim()) return;
        
        this.showLoading();
        
        fetch(`/api/search?q=${encodeURIComponent(query)}&type=${type}`)
            .then(response => response.json())
            .then(data => {
                this.updateSearchResults(data);
                this.hideLoading();
            })
            .catch(error => {
                console.error('Search error:', error);
                this.hideLoading();
            });
    }

    setupDragAndDrop() {
        const draggables = document.querySelectorAll('[draggable="true"]');
        const dropzones = document.querySelectorAll('.drop-zone');
        
        draggables.forEach(draggable => {
            draggable.addEventListener('dragstart', (e) => {
                e.dataTransfer.setData('text/plain', draggable.id);
                draggable.classList.add('dragging');
            });
            
            draggable.addEventListener('dragend', () => {
                draggable.classList.remove('dragging');
            });
        });
        
        dropzones.forEach(zone => {
            zone.addEventListener('dragover', (e) => {
                e.preventDefault();
                zone.classList.add('drag-over');
            });
            
            zone.addEventListener('dragleave', () => {
                zone.classList.remove('drag-over');
            });
            
            zone.addEventListener('drop', (e) => {
                e.preventDefault();
                zone.classList.remove('drag-over');
                
                const id = e.dataTransfer.getData('text/plain');
                const draggable = document.getElementById(id);
                
                if (draggable && zone.dataset.accept === draggable.dataset.type) {
                    zone.appendChild(draggable);
                    this.showNotification(`${draggable.dataset.type} added to timetable`, 'success');
                }
            });
        });
    }

    setupAnimations() {
        // Intersection Observer for scroll animations
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate');
                }
            });
        }, { threshold: 0.1 });
        
        document.querySelectorAll('.animate-on-scroll').forEach(el => observer.observe(el));
    }

    setupRealTimeUpdates() {
        // WebSocket for real-time updates
        if (window.WebSocket) {
            const ws = new WebSocket(`ws://${window.location.host}/ws`);
            
            ws.onmessage = (event) => {
                const data = JSON.parse(event.data);
                this.handleRealTimeUpdate(data);
            };
            
            ws.onclose = () => {
                setTimeout(() => this.setupRealTimeUpdates(), 5000);
            };
        }
    }

    handleRealTimeUpdate(data) {
        switch (data.type) {
            case 'timetable_generated':
                this.showNotification('New timetable generated!', 'success');
                this.updateTimetableDisplay(data.timetable);
                break;
            case 'conflict_detected':
                this.showNotification(`Conflict detected: ${data.message}`, 'warning');
                this.highlightConflict(data.conflict);
                break;
            case 'optimization_complete':
                this.showNotification(`Optimization complete! Score: ${data.score}%`, 'info');
                this.updateOptimizationScore(data.score);
                break;
        }
    }

    showLoading() {
        document.body.classList.add('loading');
    }

    hideLoading() {
        document.body.classList.remove('loading');
    }

    updateSearchResults(results) {
        const container = document.getElementById('search-results');
        if (container) {
            container.innerHTML = results.map(result => `
                <div class="search-result-item" data-id="${result.id}">
                    <h4>${result.title}</h4>
                    <p>${result.description}</p>
                </div>
            `).join('');
        }
    }

    updateTimetableDisplay(timetable) {
        // Update timetable visualization
        console.log('Updating timetable display:', timetable);
    }

    highlightConflict(conflict) {
        // Highlight conflicting elements
        const elements = document.querySelectorAll(`[data-id="${conflict.entity_id}"]`);
        elements.forEach(el => {
            el.classList.add('conflict-highlight');
            setTimeout(() => el.classList.remove('conflict-highlight'), 3000);
        });
    }

    updateOptimizationScore(score) {
        const scoreElement = document.getElementById('optimization-score');
        if (scoreElement) {
            scoreElement.textContent = `${score}%`;
            scoreElement.style.setProperty('--score', `${score}%`);
        }
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.UI = new SmartTimetableUI();
});
// static/js/ui-engine.js
class UIEngine {
    constructor() {
        this.components = new Map();
        this.init();
    }

    init() {
        this.registerComponents();
        this.setupEventDelegation();
        this.setupKeyboardShortcuts();
        this.setupResizeObserver();
        this.setupMutationObserver();
    }

    registerComponents() {
        // Register all UI components
        this.registerComponent('timetable', TimetableComponent);
        this.registerComponent('chart', ChartComponent);
        this.registerComponent('form', FormComponent);
        this.registerComponent('modal', ModalComponent);
        this.registerComponent('notification', NotificationComponent);
    }

    registerComponent(name, ComponentClass) {
        this.components.set(name, new ComponentClass());
    }

    setupEventDelegation() {
        document.addEventListener('click', (e) => {
            // Handle dynamic button clicks
            if (e.target.matches('[data-action]')) {
                this.handleAction(e.target.dataset.action, e.target);
            }
            
            // Handle dropdowns
            if (e.target.matches('[data-toggle="dropdown"]')) {
                this.toggleDropdown(e.target);
            }
        });
    }

    setupKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            // Ctrl/Cmd + S to save
            if ((e.ctrlKey || e.metaKey) && e.key === 's') {
                e.preventDefault();
                this.save();
            }
            
            // Escape to close modals
            if (e.key === 'Escape') {
                this.closeAllModals();
            }
            
            // Arrow keys for navigation
            if (e.key.startsWith('Arrow')) {
                this.handleArrowNavigation(e.key);
            }
        });
    }

    setupResizeObserver() {
        this.resizeObserver = new ResizeObserver((entries) => {
            entries.forEach(entry => {
                this.handleResize(entry.target, entry.contentRect);
            });
        });
        
        // Observe important containers
        document.querySelectorAll('.resizable').forEach(el => {
            this.resizeObserver.observe(el);
        });
    }

    setupMutationObserver() {
        this.mutationObserver = new MutationObserver((mutations) => {
            mutations.forEach(mutation => {
                if (mutation.type === 'childList') {
                    this.handleDOMChanges(mutation.addedNodes, mutation.removedNodes);
                }
            });
        });
        
        this.mutationObserver.observe(document.body, {
            childList: true,
            subtree: true
        });
    }

    handleAction(action, element) {
        switch (action) {
            case 'save':
                this.save();
                break;
            case 'delete':
                this.delete(element.dataset.id);
                break;
            case 'edit':
                this.edit(element.dataset.id);
                break;
            case 'duplicate':
                this.duplicate(element.dataset.id);
                break;
            case 'export':
                this.export(element.dataset.format);
                break;
            case 'import':
                this.import();
                break;
        }
    }

    toggleDropdown(button) {
        const dropdown = button.nextElementSibling;
        dropdown.classList.toggle('show');
        
        // Close other dropdowns
        document.querySelectorAll('.dropdown.show').forEach(d => {
            if (d !== dropdown) d.classList.remove('show');
        });
    }

    save() {
        // Collect all form data
        const forms = document.querySelectorAll('form[data-autosave]');
        const data = {};
        
        forms.forEach(form => {
            const formData = new FormData(form);
            data[form.id] = Object.fromEntries(formData);
        });
        
        // Send to server
        fetch('/api/save', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        })
        .then(response => response.json())
        .then(result => {
            if (result.success) {
                UI.showNotification('Changes saved successfully', 'success');
            }
        });
    }

    closeAllModals() {
        document.querySelectorAll('.modal.show').forEach(modal => {
            modal.classList.remove('show');
        });
    }

    handleArrowNavigation(key) {
        const focused = document.activeElement;
        const focusable = Array.from(document.querySelectorAll('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'));
        const currentIndex = focusable.indexOf(focused);
        
        let nextIndex;
        switch (key) {
            case 'ArrowUp':
                nextIndex = Math.max(0, currentIndex - 1);
                break;
            case 'ArrowDown':
                nextIndex = Math.min(focusable.length - 1, currentIndex + 1);
                break;
            case 'ArrowLeft':
            case 'ArrowRight':
                return; // Don't handle horizontal navigation
        }
        
        if (nextIndex !== currentIndex) {
            focusable[nextIndex].focus();
        }
    }

    handleResize(element, rect) {
        // Adjust layout based on container size
        if (rect.width < 768) {
            element.classList.add('mobile-view');
            element.classList.remove('desktop-view');
        } else {
            element.classList.add('desktop-view');
            element.classList.remove('mobile-view');
        }
    }

    handleDOMChanges(addedNodes, removedNodes) {
        // Initialize new components
        addedNodes.forEach(node => {
            if (node.nodeType === Node.ELEMENT_NODE) {
                this.initNewElements(node);
            }
        });
    }

    initNewElements(element) {
        // Initialize any new interactive elements
        element.querySelectorAll('[data-component]').forEach(el => {
            const component = el.dataset.component;
            if (this.components.has(component)) {
                this.components.get(component).init(el);
            }
        });
    }
}

// Component Classes
class TimetableComponent {
    init(element) {
        this.element = element;
        this.setupDragAndDrop();
        this.setupZoom();
        this.setupSelection();
    }

    setupDragAndDrop() {
        // Advanced drag and drop for timetable editing
        interact(this.element)
            .draggable({
                inertia: true,
                modifiers: [
                    interact.modifiers.restrictRect({
                        restriction: 'parent',
                        endOnly: true
                    })
                ],
                autoScroll: true,
                listeners: {
                    move: this.dragMoveListener
                }
            })
            .resizable({
                edges: { left: true, right: true, bottom: true, top: true },
                listeners: {
                    move: this.resizeListener
                },
                modifiers: [
                    interact.modifiers.restrictEdges({
                        outer: 'parent'
                    })
                ]
            });
    }

    setupZoom() {
        let scale = 1;
        this.element.addEventListener('wheel', (e) => {
            e.preventDefault();
            scale += e.deltaY * -0.01;
            scale = Math.min(Math.max(0.5, scale), 3);
            this.element.style.transform = `scale(${scale})`;
        });
    }

    setupSelection() {
        this.element.addEventListener('mousedown', this.startSelection);
        this.element.addEventListener('mousemove', this.updateSelection);
        this.element.addEventListener('mouseup', this.endSelection);
    }
}

class ChartComponent {
    init(element) {
        this.element = element;
        this.ctx = element.getContext('2d');
        this.data = JSON.parse(element.dataset.chartData);
        this.type = element.dataset.chartType;
        this.render();
    }

    render() {
        // Create 3D effect chart
        this.chart = new Chart(this.ctx, {
            type: this.type,
            data: this.data,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'top',
                    },
                    tooltip: {
                        mode: 'index',
                        intersect: false
                    }
                },
                hover: {
                    mode: 'nearest',
                    intersect: true
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            drawBorder: false
                        }
                    },
                    x: {
                        grid: {
                            drawBorder: false
                        }
                    }
                },
                animation: {
                    duration: 1000,
                    easing: 'easeInOutQuart'
                }
            }
        });
    }

    update(data) {
        this.chart.data = data;
        this.chart.update();
    }
}

// Initialize UI Engine
document.addEventListener('DOMContentLoaded', () => {
    window.UIEngine = new UIEngine();
});