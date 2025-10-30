// Theme Management
class ThemeManager {
    constructor() {
        this.theme = localStorage.getItem('theme') || 'light';
        this.init();
    }

    init() {
        this.applyTheme();
        this.bindEvents();
    }

    applyTheme() {
        document.documentElement.setAttribute('data-theme', this.theme);
        localStorage.setItem('theme', this.theme);
    }

    toggle() {
        this.theme = this.theme === 'light' ? 'dark' : 'light';
        this.applyTheme();
        
        // Add smooth transition effect
        document.body.style.transition = 'all 0.3s ease';
        setTimeout(() => {
            document.body.style.transition = '';
        }, 300);
    }

    bindEvents() {
        const toggleBtn = document.getElementById('themeToggle');
        if (toggleBtn) {
            toggleBtn.addEventListener('click', () => this.toggle());
        }
    }
}

// Project Runner
class ProjectRunner {
    constructor() {
        this.modal = document.getElementById('outputModal');
        this.modalTitle = document.getElementById('modalTitle');
        this.outputContent = document.getElementById('outputContent');
        this.bindEvents();
    }

    bindEvents() {
        // Close modal events
        const closeBtn = document.querySelector('.close-btn');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => this.closeModal());
        }

        // Close modal on outside click
        if (this.modal) {
            this.modal.addEventListener('click', (e) => {
                if (e.target === this.modal) {
                    this.closeModal();
                }
            });
        }

        // Close modal on Escape key
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && this.modal.style.display === 'block') {
                this.closeModal();
            }
        });
    }

    async runProject(projectId) {
        const statusElement = document.getElementById(`status-${projectId}`);
        const runBtn = document.querySelector(`[onclick="runProject('${projectId}')"]`);
        
        try {
            // Update UI to show running state
            this.updateStatus(statusElement, 'running', 'Running...');
            this.updateButton(runBtn, true);

            // Show initial message
            this.showRunningMessage(projectId);

            // Make API call with extended timeout
            const controller = new AbortController();
            const timeoutId = setTimeout(() => controller.abort(), 300000); // 5 minutes

            const response = await fetch(`/run_project/${projectId}`, {
                signal: controller.signal
            });
            
            clearTimeout(timeoutId);
            const data = await response.json();

            if (data.success) {
                this.updateStatus(statusElement, 'success', 'Completed');
                this.showOutput(data.project, data.output, data.error);
            } else {
                this.updateStatus(statusElement, 'error', 'Failed');
                if (data.timeout) {
                    this.showTimeoutError(data.error);
                } else {
                    this.showError(data.error || 'Unknown error occurred');
                }
            }

        } catch (error) {
            console.error('Error running project:', error);
            this.updateStatus(statusElement, 'error', 'Error');
            
            if (error.name === 'AbortError') {
                this.showTimeoutError('Request timed out after 5 minutes');
            } else {
                this.showError(`Network error: ${error.message}`);
            }
        } finally {
            this.updateButton(runBtn, false);
            
            // Clear status after 10 seconds for better visibility
            setTimeout(() => {
                this.clearStatus(statusElement);
            }, 10000);
        }
    }

    showRunningMessage(projectId) {
        const project = document.querySelector(`[data-project="${projectId}"] .card-title`).textContent;
        this.modalTitle.textContent = `${project} - Running`;
        this.outputContent.textContent = `🚀 Starting ${project}...\n\nThis may take a few minutes. Please wait while the AI agents are working.\n\n⏳ Processing...`;
        this.showModal();
    }

    showTimeoutError(errorMessage) {
        this.modalTitle.textContent = 'Execution Timeout';
        this.outputContent.textContent = `⏰ ${errorMessage}\n\nTip: AI agent conversations can take time. The project might still be running in the background.\n\nTry:\n1. Refresh the page and try again\n2. Check if your API key is valid\n3. Ensure you have a stable internet connection`;
        this.showModal();
    }

    updateStatus(element, type, text) {
        if (!element) return;
        
        element.className = `card-status status-${type}`;
        element.textContent = text;
    }

    clearStatus(element) {
        if (!element) return;
        
        element.className = 'card-status';
        element.textContent = '';
    }

    updateButton(button, isLoading) {
        if (!button) return;

        const icon = button.querySelector('i');
        const text = button.querySelector('span');

        if (isLoading) {
            button.disabled = true;
            button.classList.add('loading');
            if (icon) icon.className = 'fas fa-spinner fa-spin';
            if (text) text.textContent = 'Running...';
        } else {
            button.disabled = false;
            button.classList.remove('loading');
            if (icon) icon.className = 'fas fa-play';
            if (text) text.textContent = 'Run Project';
        }
    }

    showOutput(projectTitle, output, error) {
        this.modalTitle.textContent = `${projectTitle} - Output`;
        
        let content = '';
        if (output) {
            content += `=== OUTPUT ===\n${output}\n\n`;
        }
        if (error) {
            content += `=== ERRORS ===\n${error}`;
        }
        if (!output && !error) {
            content = 'Project completed successfully with no output.';
        }

        this.outputContent.textContent = content;
        this.showModal();
    }

    showError(errorMessage) {
        this.modalTitle.textContent = 'Error';
        this.outputContent.textContent = `❌ ${errorMessage}`;
        this.showModal();
    }

    showModal() {
        if (this.modal) {
            this.modal.style.display = 'block';
            document.body.style.overflow = 'hidden';
            
            // Add entrance animation
            this.modal.style.opacity = '0';
            setTimeout(() => {
                this.modal.style.opacity = '1';
            }, 10);
        }
    }

    closeModal() {
        if (this.modal) {
            this.modal.style.opacity = '0';
            setTimeout(() => {
                this.modal.style.display = 'none';
                document.body.style.overflow = '';
            }, 300);
        }
    }
}

// Card Animations
class CardAnimations {
    constructor() {
        this.init();
    }

    init() {
        this.observeCards();
        this.addHoverEffects();
    }

    observeCards() {
        const cards = document.querySelectorAll('.project-card');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry, index) => {
                if (entry.isIntersecting) {
                    setTimeout(() => {
                        entry.target.style.opacity = '1';
                        entry.target.style.transform = 'translateY(0)';
                    }, index * 100);
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });

        cards.forEach(card => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(30px)';
            card.style.transition = 'all 0.6s cubic-bezier(0.4, 0, 0.2, 1)';
            observer.observe(card);
        });
    }

    addHoverEffects() {
        const cards = document.querySelectorAll('.project-card');
        
        cards.forEach(card => {
            card.addEventListener('mouseenter', () => {
                this.addParallaxEffect(card);
            });
            
            card.addEventListener('mouseleave', () => {
                this.removeParallaxEffect(card);
            });
        });
    }

    addParallaxEffect(card) {
        card.addEventListener('mousemove', this.handleMouseMove);
    }

    removeParallaxEffect(card) {
        card.removeEventListener('mousemove', this.handleMouseMove);
        card.style.transform = 'translateY(-8px) rotateX(0deg) rotateY(0deg)';
    }

    handleMouseMove(e) {
        const card = e.currentTarget;
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        
        const rotateX = (y - centerY) / 10;
        const rotateY = (centerX - x) / 10;
        
        card.style.transform = `translateY(-8px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
    }
}

// Smooth Scrolling
class SmoothScroll {
    constructor() {
        this.init();
    }

    init() {
        // Add smooth scrolling to anchor links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', (e) => {
                e.preventDefault();
                const target = document.querySelector(anchor.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }
}

// Performance Monitoring
class PerformanceMonitor {
    constructor() {
        this.init();
    }

    init() {
        // Monitor page load performance
        window.addEventListener('load', () => {
            const loadTime = performance.now();
            console.log(`Page loaded in ${Math.round(loadTime)}ms`);
            
            // Add loaded class for animations
            document.body.classList.add('loaded');
        });
    }
}

// Global Functions (for inline event handlers)
let projectRunner;

function runProject(projectId) {
    if (projectRunner) {
        projectRunner.runProject(projectId);
    }
}

function closeModal() {
    if (projectRunner) {
        projectRunner.closeModal();
    }
}

// Initialize everything when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    // Initialize all components
    new ThemeManager();
    projectRunner = new ProjectRunner();
    new CardAnimations();
    new SmoothScroll();
    new PerformanceMonitor();
    
    // Add some visual flair
    console.log('%c🤖 Agentic AI Projects', 'color: #14b8a6; font-size: 24px; font-weight: bold;');
    console.log('%cBuilt with ❤️ by Atharva Lotankar', 'color: #a855f7; font-size: 14px;');
});

// Add some Easter eggs
document.addEventListener('keydown', (e) => {
    // Konami code easter egg
    const konamiCode = [38, 38, 40, 40, 37, 39, 37, 39, 66, 65];
    window.konamiIndex = window.konamiIndex || 0;
    
    if (e.keyCode === konamiCode[window.konamiIndex]) {
        window.konamiIndex++;
        if (window.konamiIndex === konamiCode.length) {
            // Easter egg activated!
            document.body.style.animation = 'rainbow 2s infinite';
            setTimeout(() => {
                document.body.style.animation = '';
            }, 5000);
            window.konamiIndex = 0;
        }
    } else {
        window.konamiIndex = 0;
    }
});

// Add rainbow animation for easter egg
const style = document.createElement('style');
style.textContent = `
    @keyframes rainbow {
        0% { filter: hue-rotate(0deg); }
        100% { filter: hue-rotate(360deg); }
    }
`;
document.head.appendChild(style);