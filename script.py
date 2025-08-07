# Create the complete HTML file
html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AstroNews Portal | Latest Astronomy Discoveries</title>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Exo+2:wght@300;400;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="starfield"></div>
    <div class="stars"></div>
    <div class="particles" id="particles"></div>

    <header>
        <div class="logo">AstroNews Portal</div>
        <div class="tagline">Beyond the Horizon of Discovery</div>
        <div class="last-updated">Last updated: August 7, 2025</div>
        <div class="live-indicator">
            <div class="live-dot"></div>
            Live Updates
        </div>
    </header>

    <nav class="nav-container">
        <div class="nav-buttons">
            <button class="nav-btn active" data-filter="all">All News</button>
            <button class="nav-btn" data-filter="Space Missions">Space Missions</button>
            <button class="nav-btn" data-filter="Deep Space">Deep Space</button>
            <button class="nav-btn" data-filter="Solar System">Solar System</button>
            <button class="nav-btn" data-filter="Planetary Observation">Sky Events</button>
            <button class="nav-btn" data-filter="Mars Exploration">Mars</button>
        </div>
    </nav>

    <main class="container">
        <div class="loading" id="loading">
            <div class="loading-spinner"></div>
            <p>Loading latest astronomy news...</p>
        </div>
        <div class="news-grid" id="newsGrid" style="display: none;">
            <!-- News cards will be injected here by JavaScript -->
        </div>
    </main>

    <footer>
        <p>&copy; 2025 AstroNews Portal. Design inspired by deep space aesthetics.</p>
        <p>Data provided by NASA, SpaceX, ESA, and leading astronomy institutions.</p>
    </footer>

    <script src="script.js"></script>
</body>
</html>'''

# Save HTML file
with open('index.html', 'w') as f:
    f.write(html_content)

print("index.html created successfully!")