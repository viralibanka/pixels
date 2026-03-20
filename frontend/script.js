// DOM Elements
const mobileBtn = document.getElementById('mobile-menu-btn');
const sidebar = document.getElementById('sidebar');
const overlay = document.getElementById('overlay');
const mainContent = document.querySelector('.main-content');
const navLinks = document.querySelectorAll('.nav-link');
const claimsContainer = document.getElementById('claimsContainer');
const pageTitle = document.querySelector('.page-title');

// Sample claims data for demo
const sampleClaims = [
    {
        text: "COVID vaccines contain microchips for tracking",
        status: "verified",
        time: "2 min ago",
        confidence: "98%"
    },
    {
        text: "5G towers cause cancer outbreaks",
        status: "false",
        time: "5 min ago",
        confidence: "94%"
    },
    {
        text: "Election results were manipulated by foreign powers",
        status: "false",
        time: "8 min ago",
        confidence: "91%"
    },
    {
        text: "New energy source discovered - free power for all",
        status: "processing",
        time: "12 min ago",
        confidence: "87%"
    },
    {
        text: "Climate change is a government hoax",
        status: "false",
        time: "15 min ago",
        confidence: "96%"
    }
];

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    initMobileMenu();
    initNavigation();
    initChart();
    initClaimsFeed();
    initAnimations();
    startDemoData();
});

// Mobile menu functionality
function initMobileMenu() {
    mobileBtn.addEventListener('click', toggleMobileMenu);
    overlay.addEventListener('click', closeMobileMenu);
    
    // Close menu on escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeMobileMenu();
        }
    });
}

function toggleMobileMenu() {
    sidebar.classList.toggle('active');
    overlay.classList.toggle('active');
    mobileBtn.querySelector('i').classList.toggle('fa-bars');
    mobileBtn.querySelector('i').classList.toggle('fa-times');
    mainContent.classList.toggle('shifted');
}

function closeMobileMenu() {
    sidebar.classList.remove('active');
    overlay.classList.remove('active');
    mobileBtn.querySelector('i').classList.add('fa-bars');
    mobileBtn.querySelector('i').classList.remove('fa-times');
    mainContent.classList.remove('shifted');
}

// Navigation functionality
function initNavigation() {
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const page = link.dataset.page;
            
            // Update active nav link
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');
            
            // Update page title
            const titles = {
                dashboard: 'Dashboard',
                analytics: 'Analytics',
                live: 'Live Claims',
                alerts: 'Alerts',
                settings: 'Settings'
            };
            pageTitle.textContent = titles[page] || 'Dashboard';
            
            // Close mobile menu if open
            closeMobileMenu();
        });
    });
}

// Chart initialization
function initChart() {
    const ctx = document.getElementById('verificationChart').getContext('2d');
    
    const verificationChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Verified ✅', 'False ❌', 'Processing ⏳'],
            datasets: [{
                data: [87, 12, 1],
                backgroundColor: [
                    'rgba(34, 197, 94, 0.8)',
                    'rgba(239, 68, 68, 0.8)',
                    'rgba(168, 85, 247, 0.8)'
                ],
                borderColor: [
                    'rgba(34, 197, 94, 1)',
                    'rgba(239, 68, 68, 1)',
                    'rgba(168, 85, 247, 1)'
                ],
                borderWidth: 3,
                borderRadius: 8,
                hoverOffset: 10
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 25,
                        usePointStyle: true,
                        color: '#9CA3AF',
                        font: {
                            size: 14,
                            weight: '500'
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(17, 24, 39, 0.95)',
                    titleColor: '#ffffff',
                    bodyColor: '#ffffff',
                    borderColor: 'rgba(59, 130, 246, 0.5)',
                    borderWidth: 1,
                    cornerRadius: 12,
                    displayColors: false
                }
            },
            cutout: '65%'
        }
    });

    // Animate chart on load
    setTimeout(() => {
        verificationChart.update('none');
    }, 500);
}

// Live claims feed
function initClaimsFeed() {
    // Add hover effects
    document.querySelectorAll('.claim-card').forEach(card => {
        card.addEventListener('mouseenter', () => {
            card.style.transform = 'translateY(-4px)';
        });
        card.addEventListener('mouseleave', () => {
            card.style.transform = 'translateY(0)';
        });
        
        card.addEventListener('click', () => {
            showClaimDetails(card);
        });
    });
}

function createClaimCard(claim) {
    return `
        <div class="claim-card ${claim.status}">
            <div class="claim-header">
                <span class="status-badge ${claim.status}">${claim.status.toUpperCase()}</span>
                <i class="status-dot ${claim.status}"></i>
            </div>
            <p class="claim-text">${claim.text}</p>
            <div class="claim-meta">
                <span>${claim.time}</span>
                <span>Confidence: ${claim.confidence}</span>
            </div>
        </div>
    `;
}

// Show claim details modal (placeholder)
function showClaimDetails(card) {
    const claimText = card.querySelector('.claim-text').textContent;
    console.log('Claim clicked:', claimText);
    // Here you would open a modal with detailed analysis
    alert(`Detailed analysis for: ${claimText}\n\n(Connect to your AI backend here)`);
}

// Demo data simulation
function startDemoData() {
    // Simulate live processing counter
    let liveCount = 247;
    const liveNumber = document.querySelector('.stat-number.pulse');
    
    setInterval(() => {
        liveCount += Math.floor(Math.random() * 3) - 1;
        if (liveCount < 240) liveCount = 240;
        liveNumber.textContent = liveCount;
    }, 2000);

    // Auto-scroll claims feed
    setInterval(() => {
        claimsContainer.scrollTop += 1;
        if (claimsContainer.scrollTop >= (claimsContainer.scrollHeight - claimsContainer.clientHeight)) {
            claimsContainer.scrollTop = 0;
        }
    }, 2500);

    // Add new random claims periodically
    setInterval(() => {
        addRandomClaim();
    }, 8000);
}

function addRandomClaim() {
    const claim = sampleClaims[Math.floor(Math.random() * sampleClaims.length)];
    const newCard = document.createElement('div');
    newCard.innerHTML = createClaimCard(claim);
    newCard.querySelector('.claim-card').classList.add('new');
    
    claimsContainer.insertBefore(newCard.firstElementChild, claimsContainer.firstChild);
    
    // Add event listeners to new card
    const newClaimCard = newCard.querySelector('.claim-card');
    newClaimCard.addEventListener('mouseenter', () => {
        newClaimCard.style.transform = 'translateY(-4px)';
    });
    newClaimCard.addEventListener('mouseleave', () => {
        newClaimCard.style.transform = 'translateY(0)';
    });
    newClaimCard.addEventListener('click', () => showClaimDetails(newClaimCard));
    
    // Remove "new" class after animation
    setTimeout(() => {
        newClaimCard.classList.remove('new');
    }, 1000);
    
    // Remove oldest claim after delay
    setTimeout(() => {
        if (claimsContainer.children.length > 6) {
            claimsContainer.removeChild(claimsContainer.lastElementChild);
        }
    }, 3000);
}

// Animations and interactions
function initAnimations() {
    // Animate stats on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.stat-card, .card').forEach(el => {
        observer.observe(el);
    });

    // Button ripple effect
    document.querySelectorAll('button, .btn-primary, .btn-secondary, .btn-danger').forEach(btn => {
        btn.addEventListener('click', function(e) {
            createRipple(e, this);
        });
    });
}

function createRipple(event, button) {
    const circle = document.createElement('span');
    const diameter = Math.max(button.clientWidth, button.clientHeight);
    const radius = diameter / 2;

    circle.style.width = circle.style.height = `${diameter}px`;
    circle.style.left = `${event.clientX - button.offsetLeft - radius}px`;
    circle.style.top = `${event.clientY - button.offsetTop - radius}px`;
    circle.classList.add('ripple');

    const ripple = button.getElementsByClassName('ripple')[0];
    if (ripple) {
        ripple.remove();
    }

    button.appendChild(circle);
}

// Responsive behavior
function handleResize() {
    if (window.innerWidth >= 1024) {
        closeMobileMenu();
    }
}

window.addEventListener('resize', handleResize);

// Real-time API integration template (uncomment and modify for your backend)
async function fetchLiveClaims() {
    try {
        // const response = await fetch('/api/live-claims');
        // const claims = await response.json();
        // updateClaimsFeed(claims);
    } catch (error) {
        console.error('Error fetching claims:', error);
    }
}

// WebSocket connection template
function initWebSocket() {
    // const ws = new WebSocket('ws://your-api.com/ws');
    // ws.onmessage = (event) => {
    //     const claim = JSON.parse(event.data);
    //     addLiveClaim(claim);
    // };
}

// Export functions for external use
window.ClaimWatchApp = {
    addClaim: addRandomClaim,
    updateStats: (stats) => {
        // Update stats with real data
        console.log('Updating stats:', stats);
    },
    refreshChart: () => {
        // Refresh chart data
    }
};

console.log('🚀 ClaimWatch AI Frontend loaded successfully!');
console.log('📊 Connect your backend API to start receiving real claims!');