#!/usr/bin/env python3
"""
SEO Optimizer for Ayishik Gupta Portfolio
Enhances HTML files with improved SEO metadata while preserving existing UI/functionality
"""

import os
import re
from pathlib import Path

# Configuration
SITE_URL = "https://agharsh2607.github.io/ayishik-portfolio"
SITE_TITLE = "Ayishik Gupta | Cybersecurity & Software Developer"
SITE_DESCRIPTION = "Explore Ayishik Gupta's professional portfolio, cybersecurity projects, software development skills, certifications and technical achievements. B.Tech CSE Cybersecurity student at SRMIST."
KEYWORDS = "Ayishik Gupta, Cybersecurity Portfolio, Software Developer, SRMIST, GitHub Projects, Network Security, Python Developer, Full Stack Developer, Phishing Detection, Web Development, B.Tech CSE"

# Project-specific metadata
PROJECT_METADATA = {
    'ubnad': {
        'title': 'UBNAD - Network Security Monitor | Ayishik Gupta',
        'description': 'UBNAD is a Windows network monitoring tool that tracks outbound traffic and identifies applications. Built with Python, Scapy, psutil, and SQLite by Ayishik Gupta.',
        'keywords': 'UBNAD, Network Security, Network Monitor, Python, Scapy, Cybersecurity Project'
    },
    'phishguard': {
        'title': 'PhishGuard - Phishing Detection API | Ayishik Gupta',
        'description': 'PhishGuard is a multilingual phishing detection API using machine learning. Built with Python, FastAPI, TF-IDF, and SVM by Ayishik Gupta.',
        'keywords': 'PhishGuard, Phishing Detection, Machine Learning, FastAPI, Cybersecurity, Python'
    },
    'stylenest': {
        'title': 'StyleNest AI - Interior Design Tool | Ayishik Gupta',
        'description': 'StyleNest AI is an AI-powered interior design tool with 3D visualization. Built with React, Node.js, Supabase, and React Three Fiber by Ayishik Gupta.',
        'keywords': 'StyleNest AI, Interior Design, React, 3D Visualization, AI Application'
    },
    'eco-traveller': {
        'title': 'Eco Traveller - Sustainable Travel Planner | Ayishik Gupta',
        'description': 'Eco Traveller is a sustainable travel planning platform that calculates route emissions. Built with JavaScript, HTML, CSS, and Node.js by Ayishik Gupta.',
        'keywords': 'Eco Traveller, Sustainable Travel, Green Technology, Full Stack Development'
    },
    'trace': {
        'title': 'TRACE// - Data Visualization | Ayishik Gupta',
        'description': 'TRACE// is an interactive data visualization project exploring music and spending habits. Built with React, TypeScript, D3.js, and Vite by Ayishik Gupta.',
        'keywords': 'TRACE, Data Visualization, D3.js, React, TypeScript, Interactive Design'
    },
    'celerity': {
        'title': 'Celerity Transit - College Bus Tracker | Ayishik Gupta',
        'description': 'Celerity Transit is a real-time college bus tracking system with arrival estimates. Built with JavaScript, Node.js, WebSockets, and GTFS by Ayishik Gupta.',
        'keywords': 'Celerity Transit, Bus Tracker, Real-time Tracking, WebSockets, Node.js'
    }
}


def add_seo_meta_tags(html_content, page_type='home', project_name=None):
    """Add or update SEO meta tags in HTML"""
    
    # Determine page-specific metadata
    if page_type == 'project' and project_name in PROJECT_METADATA:
        meta = PROJECT_METADATA[project_name]
        title = meta['title']
        description = meta['description']
        keywords = meta['keywords']
        canonical = f"{SITE_URL}/work/{project_name}/"
        og_image = f"{SITE_URL}/social.png"
    else:
        title = SITE_TITLE
        description = SITE_DESCRIPTION
        keywords = KEYWORDS
        canonical = SITE_URL + "/"
        og_image = f"{SITE_URL}/social.png"
    
    # Update or add language attribute to <html> tag
    html_content = re.sub(
        r'<html[^>]*>',
        '<html lang="en">',
        html_content,
        count=1
    )
    
    # Enhanced meta tags to add (if not present)
    meta_tags = f'''
    <!-- SEO Meta Tags -->
    <meta name="keywords" content="{keywords}">
    <meta name="author" content="Ayishik Gupta">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <link rel="canonical" href="{canonical}">
    
    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:site_name" content="Ayishik Gupta Portfolio">
    <meta property="og:locale" content="en_US">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Ayishik Gupta - Cybersecurity and Software Developer Portfolio">
    
    <!-- Twitter Card -->
    <meta name="twitter:site" content="@ayishikgupta">
    <meta name="twitter:creator" content="@ayishikgupta">
    <meta name="twitter:image:alt" content="Ayishik Gupta Portfolio Preview">
    
    <!-- Additional SEO -->
    <meta name="theme-color" content="#000000">
    <meta name="msapplication-TileColor" content="#000000">
    
    <!-- Verification Tags (Placeholders) -->
    <!-- <meta name="google-site-verification" content="YOUR_GOOGLE_VERIFICATION_CODE"> -->
    <!-- <meta name="msvalidate.01" content="YOUR_BING_VERIFICATION_CODE"> -->
'''
    
    # Insert meta tags before </head>
    if '</head>' in html_content:
        # Check if keywords meta already exists
        if 'name="keywords"' not in html_content:
            html_content = html_content.replace('</head>', meta_tags + '</head>')
    
    # Update existing canonical URL if present
    html_content = re.sub(
        r'<link rel="canonical" href="[^"]*"',
        f'<link rel="canonical" href="{canonical}"',
        html_content
    )
    
    # Update existing OG URLs
    html_content = re.sub(
        r'<meta property="og:url" content="[^"]*"',
        f'<meta property="og:url" content="{canonical}"',
        html_content
    )
    
    # Update image URLs to absolute
    html_content = re.sub(
        r'<meta property="og:image" content="/social\.png"',
        f'<meta property="og:image" content="{og_image}"',
        html_content
    )
    html_content = re.sub(
        r'<meta name="twitter:image" content="/social\.png"',
        f'<meta name="twitter:image" content="{og_image}"',
        html_content
    )
    
    return html_content


def add_structured_data(html_content, page_type='home', project_name=None):
    """Add or enhance JSON-LD structured data"""
    
    # Base Person schema (already exists, but enhance if needed)
    person_schema = '''{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Ayishik Gupta",
  "url": "''' + SITE_URL + '''",
  "image": "''' + SITE_URL + '''/images/ayishik-hd.webp",
  "sameAs": [
    "https://github.com/Agharsh2607",
    "https://www.linkedin.com/in/ayishikgupta/"
  ],
  "jobTitle": "Cybersecurity & Software Developer",
  "worksFor": {
    "@type": "CollegeOrUniversity",
    "name": "SRM Institute of Science and Technology"
  },
  "alumniOf": {
    "@type": "CollegeOrUniversity",
    "name": "SRM Institute of Science and Technology"
  },
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Chennai",
    "addressCountry": "IN"
  },
  "email": "oyisikkrgupta@gmail.com",
  "knowsAbout": [
    "Cybersecurity",
    "Software Development",
    "Network Security",
    "Machine Learning",
    "Full Stack Development",
    "Python",
    "JavaScript",
    "React",
    "UI Design"
  ],
  "description": "B.Tech CSE Cybersecurity student at SRMIST specializing in network security, software development, and AI applications"
}'''
    
    # Website schema
    website_schema = '''{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Ayishik Gupta Portfolio",
  "url": "''' + SITE_URL + '''",
  "description": "Professional portfolio showcasing cybersecurity projects, software development work, and technical achievements",
  "author": {
    "@type": "Person",
    "name": "Ayishik Gupta"
  },
  "inLanguage": "en-US"
}'''
    
    # ProfilePage schema
    profile_schema = '''{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "dateCreated": "2024-01-01",
  "dateModified": "2026-12-23",
  "mainEntity": {
    "@type": "Person",
    "name": "Ayishik Gupta",
    "description": "Cybersecurity & Software Developer"
  }
}'''
    
    # Combine schemas
    combined_schema = f'''<script type="application/ld+json">
{person_schema}
</script>
<script type="application/ld+json">
{website_schema}
</script>
<script type="application/ld+json">
{profile_schema}
</script>'''
    
    # Only add if structured data section doesn't have all schemas
    if 'WebSite' not in html_content and '<script type="application/ld+json">' in html_content:
        # Add after existing ld+json
        html_content = re.sub(
            r'(</script>)(\s*<a href="#content")',
            r'\1\n' + combined_schema + r'\2',
            html_content,
            count=1
        )
    
    return html_content


def add_image_alt_texts(html_content):
    """Add descriptive alt text to images missing them"""
    
    # Pattern: img tags with empty alt or alt=""
    replacements = {
        'src="/images/ayishik-hd.webp"[^>]*alt=""': 'src="/images/ayishik-hd.webp" alt="Ayishik Gupta - Cybersecurity and Software Developer"',
        'src="/images/spider.webp"': 'src="/images/spider.webp" alt="Spider-Man themed logo decoration"',
        'src="/images/eleet.webp"': 'src="/images/eleet.webp" alt="Eleet organization logo"',
    }
    
    for pattern, replacement in replacements.items():
        html_content = re.sub(pattern, replacement, html_content)
    
    return html_content


def optimize_html_file(file_path):
    """Optimize a single HTML file"""
    print(f"Optimizing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Determine page type
        page_type = 'home'
        project_name = None
        
        if '/work/' in str(file_path):
            page_type = 'project'
            # Extract project name from path
            for proj in PROJECT_METADATA.keys():
                if f'/work/{proj}/' in str(file_path) or f'\\work\\{proj}\\' in str(file_path):
                    project_name = proj
                    break
        
        # Apply optimizations
        content = add_seo_meta_tags(content, page_type, project_name)
        content = add_structured_data(content, page_type, project_name)
        content = add_image_alt_texts(content)
        
        # Write back
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✓ Optimized: {file_path}")
        return True
        
    except Exception as e:
        print(f"✗ Error optimizing {file_path}: {e}")
        return False


def main():
    """Main optimization function"""
    base_path = Path(__file__).parent
    
    # Files to optimize
    html_files = [
        base_path / 'index.html',
        base_path / '404.html',
        base_path / '404' / 'index.html',
        base_path / 'work' / 'ubnad' / 'index.html',
        base_path / 'work' / 'phishguard' / 'index.html',
        base_path / 'work' / 'stylenest' / 'index.html',
        base_path / 'work' / 'eco-traveller' / 'index.html',
        base_path / 'work' / 'trace' / 'index.html',
        base_path / 'work' / 'celerity' / 'index.html',
    ]
    
    optimized_count = 0
    for file_path in html_files:
        if file_path.exists():
            if optimize_html_file(file_path):
                optimized_count += 1
    
    print(f"\n✓ Optimization complete! {optimized_count} files optimized.")
    print(f"\nNext steps:")
    print(f"1. Review the optimized files")
    print(f"2. Update SITE_URL in seo-config.js with your production domain")
    print(f"3. Add verification codes to HTML files when ready")
    print(f"4. Test with: npx serve (or python -m http.server)")
    print(f"5. Deploy to your hosting platform")


if __name__ == '__main__':
    main()
