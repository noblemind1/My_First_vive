# Update the astronomy_news.json file to match the structure expected by the JavaScript
import json

# Updated news data structure to match JavaScript expectations
astronomy_news_updated = [
    {
        "id": 1,
        "title": "SpaceX Crew-10 Returns to Earth Today",
        "summary": "NASA and SpaceX are targeting no earlier than 12:05 p.m. EDT, Thursday, Aug. 7, for the undocking of the agency's SpaceX Crew-10 mission from the International Space Station. The crew has completed their 6-month mission conducting scientific experiments and maintenance.",
        "date": "August 7, 2025",
        "category": "Space Missions",
        "source": "NASA/SpaceX",
        "featured": True
    },
    {
        "id": 2,
        "title": "James Webb Discovers 2,500+ Hidden Galaxies",
        "summary": "Webb's revisit to the iconic Hubble Ultra Deep Field reveals over 2,500 galaxies, many from the first billion years of cosmic history. This unprecedented deep field image provides new insights into early universe formation and galaxy evolution.",
        "date": "August 5, 2025",
        "category": "Deep Space",
        "source": "NASA/ESA/CSA",
        "featured": False
    },
    {
        "id": 3,
        "title": "Perseid Meteor Shower Peaks Tonight",
        "summary": "The celebrated annual meteor shower peaks on August 12-13, producing up to 60 meteors per hour. Though a nearly full Moon will wash out fainter meteors, the brightest fireballs will still be visible to observers in dark locations.",
        "date": "August 12-13, 2025",
        "category": "Planetary Observation",
        "source": "NASA",
        "featured": False
    },
    {
        "id": 4,
        "title": "Interstellar Comet 3I/ATLAS Discovered",
        "summary": "NASA's ATLAS survey telescope discovered the third known interstellar comet, 3I/ATLAS, arriving from the constellation Sagittarius. The comet poses no threat to Earth and offers scientists a rare glimpse of material from another star system.",
        "date": "July 15, 2025",
        "category": "Solar System",
        "source": "NASA",
        "featured": False
    },
    {
        "id": 5,
        "title": "Mars Rover Curiosity Celebrates 13 Years",
        "summary": "NASA's Curiosity rover marks 13 years on Mars with new autonomous capabilities and continued exploration of ancient Martian climate. Recent discoveries include evidence of seasonal methane variations and complex organic molecules in Martian rocks.",
        "date": "August 6, 2025",
        "category": "Mars Exploration",
        "source": "NASA JPL",
        "featured": False
    },
    {
        "id": 6,
        "title": "James Webb Spots Primordial Black Holes",
        "summary": "JWST observations reveal nine mysterious light sources from when the universe was only 100-200 million years old. These could be primordial black holes formed shortly after the Big Bang, offering clues about dark matter and early cosmic evolution.",
        "date": "August 4, 2025",
        "category": "Deep Space",
        "source": "Scientific American",
        "featured": False
    },
    {
        "id": 7,
        "title": "Venus-Jupiter Conjunction This Weekend",
        "summary": "The two brightest planets appear closest on August 11th and 12th, separated by only about a degree in the early morning sky. This spectacular conjunction will be visible worldwide before sunrise, weather permitting.",
        "date": "August 11-12, 2025",
        "category": "Planetary Observation",
        "source": "NASA",
        "featured": False
    },
    {
        "id": 8,
        "title": "Webb Telescope Finds Lonely Planet Builders",
        "summary": "James Webb Space Telescope finds giant, lonely exoplanets can build their own planetary friends without a parent star. These rogue planets may form their own mini-systems in the depths of interstellar space.",
        "date": "July 30, 2025",
        "category": "Deep Space",
        "source": "NASA/ESA",
        "featured": False
    }
]

# Save updated JSON file
with open('astronomy_news.json', 'w') as f:
    json.dump(astronomy_news_updated, f, indent=2)

# Create a simple README file with setup instructions
readme_content = '''# AstroNews Portal

A stunning sci-fi themed astronomy news website with real-time updates and interactive features.

## 🌟 Features

- **Sci-Fi Design**: Animated starfield background with floating particles
- **Responsive Layout**: Works perfectly on desktop, tablet, and mobile
- **Interactive Filtering**: Filter news by categories (Space Missions, Deep Space, etc.)
- **Live Updates**: Simulated real-time news updates
- **Smooth Animations**: Beautiful hover effects and transitions
- **Modern Typography**: Using Orbitron and Exo 2 fonts for that futuristic look

## 📁 Files Included

- `index.html` - Main HTML structure
- `styles.css` - All CSS styling and animations
- `script.js` - JavaScript functionality and interactivity
- `astronomy_news.json` - Sample news data (optional, data is embedded in JS)

## 🚀 How to Run

1. **Simple Local Setup**:
   - Download all files to a folder
   - Open `index.html` in any modern web browser
   - That's it! No server required for basic functionality.

2. **With Local Server** (recommended for full functionality):
   ```bash
   # Using Python 3
   python -m http.server 8000
   
   # Using Node.js
   npx http-server
   
   # Using PHP
   php -S localhost:8000
   ```
   Then visit `http://localhost:8000`

3. **Deploy Online**:
   - Upload files to any web hosting service
   - Works great with GitHub Pages, Netlify, Vercel, etc.

## 🎨 Customization

### Colors
The main color scheme uses:
- Primary: `#00ffff` (Cyan)
- Secondary: `#ff00ff` (Magenta)
- Accent: `#ffff00` (Yellow)
- Background: `#0a0a0f` (Dark blue/black)

### Fonts
- Headlines: Orbitron (sci-fi style)
- Body text: Exo 2 (modern, readable)

### Adding More News
Edit the `newsData` array in `script.js` or modify `astronomy_news.json` if using external data.

## 🌐 Browser Support

- Chrome 60+
- Firefox 60+  
- Safari 12+
- Edge 79+

## 📱 Mobile Responsive

The website automatically adapts to different screen sizes:
- Desktop: Full grid layout with all effects
- Tablet: Responsive grid with optimized spacing
- Mobile: Single column layout with touch-friendly navigation

## ⚡ Performance

- Optimized animations using CSS transforms
- Efficient particle system
- Lazy loading for images (when implemented)
- Minimal JavaScript footprint

## 🔮 Future Enhancements

- Connect to real astronomy APIs (NASA, SpaceX, etc.)
- Add detailed article modal windows
- Implement search functionality
- Add dark/light theme toggle
- Include image galleries
- Add social sharing buttons

## 📧 Support

For questions or suggestions about this astronomy news website, feel free to reach out!

---

**Built with ❤️ for space enthusiasts and web developers**

*Keep looking up! 🌌*
'''

with open('README.md', 'w') as f:
    f.write(readme_content)

print("README.md created successfully!")
print("\n" + "="*60)
print("🌟 COMPLETE WEBSITE FILES READY! 🌟")
print("="*60)
print("\nFiles created:")
print("✅ index.html - Main HTML structure")
print("✅ styles.css - Complete CSS with animations") 
print("✅ script.js - Interactive JavaScript functionality")
print("✅ astronomy_news.json - Sample news data")
print("✅ README.md - Setup and customization guide")
print("\n" + "="*60)
print("🚀 Ready to launch your astronomy news website!")
print("Simply open index.html in a web browser to view.")
print("="*60)