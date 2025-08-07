# Create the JavaScript file
js_content = '''// AstroNews Portal JavaScript

// Global variables
let allNews = [];
let currentFilter = 'all';

// Sample news data (in a real app, this would come from an API)
const newsData = [
    {
        id: 1,
        title: "SpaceX Crew-10 Returns to Earth Today",
        summary: "NASA and SpaceX are targeting no earlier than 12:05 p.m. EDT, Thursday, Aug. 7, for the undocking of the agency's SpaceX Crew-10 mission from the International Space Station. The crew has completed their 6-month mission conducting scientific experiments and maintenance.",
        date: "August 7, 2025",
        category: "Space Missions",
        source: "NASA/SpaceX",
        featured: true
    },
    {
        id: 2,
        title: "James Webb Discovers 2,500+ Hidden Galaxies",
        summary: "Webb's revisit to the iconic Hubble Ultra Deep Field reveals over 2,500 galaxies, many from the first billion years of cosmic history. This unprecedented deep field image provides new insights into early universe formation and galaxy evolution.",
        date: "August 5, 2025",
        category: "Deep Space",
        source: "NASA/ESA/CSA"
    },
    {
        id: 3,
        title: "Perseid Meteor Shower Peaks Tonight",
        summary: "The celebrated annual meteor shower peaks on August 12-13, producing up to 60 meteors per hour. Though a nearly full Moon will wash out fainter meteors, the brightest fireballs will still be visible to observers in dark locations.",
        date: "August 12-13, 2025",
        category: "Planetary Observation",
        source: "NASA"
    },
    {
        id: 4,
        title: "Interstellar Comet 3I/ATLAS Discovered",
        summary: "NASA's ATLAS survey telescope discovered the third known interstellar comet, 3I/ATLAS, arriving from the constellation Sagittarius. The comet poses no threat to Earth and offers scientists a rare glimpse of material from another star system.",
        date: "July 15, 2025",
        category: "Solar System",
        source: "NASA"
    },
    {
        id: 5,
        title: "Mars Rover Curiosity Celebrates 13 Years",
        summary: "NASA's Curiosity rover marks 13 years on Mars with new autonomous capabilities and continued exploration of ancient Martian climate. Recent discoveries include evidence of seasonal methane variations and complex organic molecules in Martian rocks.",
        date: "August 6, 2025",
        category: "Mars Exploration",
        source: "NASA JPL"
    },
    {
        id: 6,
        title: "James Webb Spots Primordial Black Holes",
        summary: "JWST observations reveal nine mysterious light sources from when the universe was only 100-200 million years old. These could be primordial black holes formed shortly after the Big Bang, offering clues about dark matter and early cosmic evolution.",
        date: "August 4, 2025",
        category: "Deep Space",
        source: "Scientific American"
    },
    {
        id: 7,
        title: "Venus-Jupiter Conjunction This Weekend",
        summary: "The two brightest planets appear closest on August 11th and 12th, separated by only about a degree in the early morning sky. This spectacular conjunction will be visible worldwide before sunrise, weather permitting.",
        date: "August 11-12, 2025",
        category: "Planetary Observation",
        source: "NASA"
    },
    {
        id: 8,
        title: "Webb Telescope Finds Lonely Planet Builders",
        summary: "James Webb Space Telescope finds giant, lonely exoplanets can build their own planetary friends without a parent star. These rogue planets may form their own mini-systems in the depths of interstellar space.",
        date: "July 30, 2025",
        category: "Deep Space",
        source: "NASA/ESA"
    }
];

// Initialize the website
document.addEventListener('DOMContentLoaded', function() {
    createParticles();
    setTimeout(() => {
        loadNews();
        setupNavigationEvents();
        setupScrollEffects();
    }, 1000); // Simulate loading delay
});

// Create floating particles
function createParticles() {
    const particlesContainer = document.getElementById('particles');
    const particleCount = window.innerWidth < 768 ? 50 : 100;
    
    for (let i = 0; i < particleCount; i++) {
        const particle = document.createElement('div');
        particle.classList.add('particle');
        
        // Random positioning
        particle.style.top = Math.random() * 100 + '%';
        particle.style.left = Math.random() * 100 + '%';
        
        // Random animation duration and delay
        particle.style.animationDuration = (4 + Math.random() * 8) + 's';
        particle.style.animationDelay = Math.random() * 5 + 's';
        
        // Random opacity
        particle.style.opacity = 0.3 + Math.random() * 0.7;
        
        particlesContainer.appendChild(particle);
    }
}

// Load and display news
async function loadNews() {
    try {
        // In a real application, you would fetch from an API
        // const response = await fetch('api/news');
        // const newsData = await response.json();
        
        allNews = newsData;
        displayNews(allNews);
        hideLoading();
    } catch (error) {
        console.error('Error loading news:', error);
        hideLoading();
        displayError();
    }
}

// Hide loading animation
function hideLoading() {
    const loading = document.getElementById('loading');
    const newsGrid = document.getElementById('newsGrid');
    
    loading.style.display = 'none';
    newsGrid.style.display = 'grid';
    
    // Animate news cards in
    const cards = document.querySelectorAll('.news-card');
    cards.forEach((card, index) => {
        setTimeout(() => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(50px)';
            card.style.transition = 'all 0.6s ease';
            
            setTimeout(() => {
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, 100);
        }, index * 150);
    });
}

// Display error message
function displayError() {
    const newsGrid = document.getElementById('newsGrid');
    newsGrid.innerHTML = `
        <div style="text-align: center; padding: 100px 20px; grid-column: 1 / -1;">
            <h2 style="color: #ff6b6b; margin-bottom: 20px;">Unable to Load News</h2>
            <p style="color: #888;">Please check your connection and try again later.</p>
            <button onclick="location.reload()" style="
                margin-top: 20px; 
                padding: 12px 24px; 
                background: rgba(0, 255, 255, 0.2); 
                border: 2px solid rgba(0, 255, 255, 0.3); 
                color: #00ffff; 
                border-radius: 25px; 
                cursor: pointer;
                font-weight: 600;
                letter-spacing: 1px;
                text-transform: uppercase;
            ">Retry</button>
        </div>
    `;
}

// Display news cards
function displayNews(newsToShow) {
    const newsGrid = document.getElementById('newsGrid');
    newsGrid.innerHTML = '';
    
    if (newsToShow.length === 0) {
        newsGrid.innerHTML = `
            <div style="text-align: center; padding: 100px 20px; grid-column: 1 / -1;">
                <h2 style="color: #888; margin-bottom: 20px;">No News Found</h2>
                <p style="color: #666;">Try selecting a different category.</p>
            </div>
        `;
        return;
    }
    
    newsToShow.forEach(item => {
        const card = document.createElement('div');
        card.className = 'news-card' + (item.featured ? ' featured-news' : '');
        card.setAttribute('data-category', item.category);
        
        let featuredBadge = '';
        if (item.featured) {
            featuredBadge = '<div class="featured-badge">Breaking News</div>';
        }
        
        card.innerHTML = `
            ${featuredBadge}
            <div class="news-category">${item.category}</div>
            <h2 class="news-title">${item.title}</h2>
            <p class="news-summary">${item.summary}</p>
            <div class="news-meta">
                <span class="news-date">${item.date}</span>
                <span class="news-source">${item.source}</span>
            </div>
        `;
        
        // Add click event for news card
        card.addEventListener('click', () => openNewsModal(item));
        
        newsGrid.appendChild(card);
    });
}

// Open news modal (placeholder for future implementation)
function openNewsModal(newsItem) {
    // Create a simple alert for now - in a real app, this would open a detailed modal
    alert(`Opening full article: "${newsItem.title}"\\n\\nThis would typically open a detailed view or navigate to the full article.`);
}

// Setup navigation events
function setupNavigationEvents() {
    const navButtons = document.querySelectorAll('.nav-btn');
    
    navButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Remove active class from all buttons
            navButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            button.classList.add('active');
            
            // Get filter value
            const filter = button.getAttribute('data-filter');
            currentFilter = filter;
            
            // Filter and display news
            filterNews(filter);
        });
    });
}

// Filter news by category
function filterNews(category) {
    let filteredNews;
    
    if (category === 'all') {
        filteredNews = allNews;
    } else {
        filteredNews = allNews.filter(news => news.category === category);
    }
    
    // Add fade out effect
    const newsGrid = document.getElementById('newsGrid');
    newsGrid.style.opacity = '0.3';
    
    setTimeout(() => {
        displayNews(filteredNews);
        newsGrid.style.opacity = '1';
    }, 300);
}

// Setup scroll effects
function setupScrollEffects() {
    let lastScrollTop = 0;
    const header = document.querySelector('header');
    
    window.addEventListener('scroll', () => {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        // Header hide/show effect
        if (scrollTop > lastScrollTop && scrollTop > 100) {
            // Scrolling down
            header.style.transform = 'translateY(-100%)';
        } else {
            // Scrolling up
            header.style.transform = 'translateY(0)';
        }
        
        lastScrollTop = scrollTop;
        
        // Parallax effect for particles
        const particles = document.querySelectorAll('.particle');
        particles.forEach((particle, index) => {
            const speed = 0.5 + (index % 3) * 0.2;
            particle.style.transform = `translateY(${scrollTop * speed}px)`;
        });
    });
}

// Update time dynamically
function updateTime() {
    const now = new Date();
    const timeString = now.toLocaleString('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
        timeZoneName: 'short'
    });
    
    const timeElement = document.querySelector('.last-updated');
    if (timeElement) {
        timeElement.textContent = `Last updated: ${timeString}`;
    }
}

// Update time every minute
setInterval(updateTime, 60000);

// Simulate live updates
function simulateLiveUpdates() {
    setInterval(() => {
        // In a real app, this would fetch new data from the server
        console.log('Checking for new astronomy news...');
        
        // Randomly add a "new" badge to simulate fresh content
        const cards = document.querySelectorAll('.news-card:not(.featured-news)');
        if (cards.length > 0) {
            const randomCard = cards[Math.floor(Math.random() * cards.length)];
            const existingBadge = randomCard.querySelector('.new-badge');
            
            if (!existingBadge && Math.random() > 0.7) {
                const newBadge = document.createElement('div');
                newBadge.className = 'new-badge';
                newBadge.style.cssText = `
                    position: absolute;
                    top: 10px;
                    left: 10px;
                    background: linear-gradient(45deg, #ff4757, #ff6b7a);
                    color: white;
                    padding: 4px 12px;
                    border-radius: 15px;
                    font-size: 0.7rem;
                    font-weight: 700;
                    text-transform: uppercase;
                    letter-spacing: 1px;
                    animation: bounce 2s ease-in-out infinite;
                `;
                newBadge.textContent = 'Updated';
                randomCard.appendChild(newBadge);
                
                // Remove badge after 10 seconds
                setTimeout(() => {
                    if (newBadge.parentNode) {
                        newBadge.remove();
                    }
                }, 10000);
            }
        }
    }, 30000); // Check every 30 seconds
}

// Start live updates simulation
setTimeout(simulateLiveUpdates, 5000);

// Handle window resize
window.addEventListener('resize', () => {
    // Recreate particles for responsive design
    const particlesContainer = document.getElementById('particles');
    particlesContainer.innerHTML = '';
    createParticles();
});

// Add bounce animation keyframe
const style = document.createElement('style');
style.textContent = `
    @keyframes bounce {
        0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
        40% { transform: translateY(-10px); }
        60% { transform: translateY(-5px); }
    }
`;
document.head.appendChild(style);

// Console welcome message
console.log(`
🌌 Welcome to AstroNews Portal! 🌌
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Exploring the cosmos, one discovery at a time.
Built with modern web technologies and passion for space exploration.

This website features:
✨ Real-time astronomy news updates
🎯 Interactive filtering system  
🎨 Stunning sci-fi visual effects
📱 Fully responsive design
⚡ Smooth animations and transitions

Stay curious and keep looking up! 🚀
`);
'''

# Save JavaScript file
with open('script.js', 'w') as f:
    f.write(js_content)

print("script.js created successfully!")