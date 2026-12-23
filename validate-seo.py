#!/usr/bin/env python3
"""
SEO Validation Script
Validates that all SEO improvements are correctly implemented
"""

import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse


def check_file_exists(filepath):
    """Check if a file exists"""
    return Path(filepath).exists()


def validate_html_meta_tags(filepath):
    """Validate HTML file has proper meta tags"""
    issues = []
    
    if not check_file_exists(filepath):
        return [f"❌ File not found: {filepath}"]
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for required meta tags
    checks = {
        'Title tag': r'<title>.*?</title>',
        'Meta description': r'<meta name="description"',
        'Meta keywords': r'<meta name="keywords"',
        'Canonical URL': r'<link rel="canonical"',
        'Language attribute': r'<html lang="en">',
        'Open Graph title': r'<meta property="og:title"',
        'Open Graph description': r'<meta property="og:description"',
        'Open Graph image': r'<meta property="og:image"',
        'Open Graph URL': r'<meta property="og:url"',
        'Twitter card': r'<meta name="twitter:card"',
        'Robots meta': r'<meta name="robots"',
    }
    
    for check_name, pattern in checks.items():
        if not re.search(pattern, content, re.IGNORECASE):
            issues.append(f"⚠️  Missing: {check_name}")
    
    # Check for structured data
    if '<script type="application/ld+json">' not in content:
        issues.append("⚠️  Missing: JSON-LD structured data")
    
    return issues if issues else ["✅ All meta tags present"]


def validate_sitemap(filepath):
    """Validate sitemap.xml"""
    issues = []
    
    if not check_file_exists(filepath):
        return ["❌ sitemap.xml not found"]
    
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        
        # Check namespace
        if 'sitemaps.org' not in root.tag:
            issues.append("⚠️  Invalid sitemap namespace")
        
        # Count URLs
        urls = root.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}url')
        if len(urls) == 0:
            issues.append("❌ No URLs found in sitemap")
        else:
            issues.append(f"✅ Found {len(urls)} URLs in sitemap")
        
        # Check each URL
        for url in urls:
            loc = url.find('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
            if loc is not None:
                url_text = loc.text
                # Validate URL format
                parsed = urlparse(url_text)
                if not parsed.scheme or not parsed.netloc:
                    issues.append(f"⚠️  Invalid URL format: {url_text}")
        
    except ET.ParseError as e:
        issues.append(f"❌ XML parse error: {e}")
    except Exception as e:
        issues.append(f"❌ Error validating sitemap: {e}")
    
    return issues if issues else ["✅ Sitemap is valid"]


def validate_robots_txt(filepath):
    """Validate robots.txt"""
    issues = []
    
    if not check_file_exists(filepath):
        return ["❌ robots.txt not found"]
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check for required directives
    if 'User-agent:' not in content:
        issues.append("⚠️  Missing User-agent directive")
    
    if 'Sitemap:' not in content:
        issues.append("⚠️  Missing Sitemap directive")
    
    if 'Allow:' not in content and 'Disallow:' not in content:
        issues.append("⚠️  Missing Allow or Disallow directive")
    
    # Check sitemap URL is absolute
    sitemap_match = re.search(r'Sitemap:\s*(.+)', content)
    if sitemap_match:
        sitemap_url = sitemap_match.group(1).strip()
        if not sitemap_url.startswith('http'):
            issues.append("⚠️  Sitemap URL should be absolute (start with https://)")
        else:
            issues.append(f"✅ Sitemap URL: {sitemap_url}")
    
    return issues if issues else ["✅ robots.txt is valid"]


def validate_images_have_alt(filepath):
    """Check if images have alt text"""
    issues = []
    
    if not check_file_exists(filepath):
        return [f"❌ File not found: {filepath}"]
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all img tags
    img_tags = re.findall(r'<img[^>]*>', content, re.IGNORECASE)
    
    missing_alt = 0
    for img in img_tags:
        if 'alt=' not in img.lower():
            missing_alt += 1
        elif 'alt=""' in img:
            # Check if it's decorative (should be ignored)
            if 'aria-hidden="true"' not in img:
                missing_alt += 1
    
    if missing_alt > 0:
        issues.append(f"⚠️  {missing_alt} images missing descriptive alt text")
    else:
        issues.append(f"✅ All images have alt text")
    
    return issues


def main():
    """Run all validation checks"""
    print("=" * 70)
    print("SEO VALIDATION REPORT")
    print("Ayishik Gupta Portfolio")
    print("=" * 70)
    print()
    
    base_path = Path(__file__).parent
    
    # Test files
    test_files = [
        ('Homepage', base_path / 'index.html'),
        ('404 Page', base_path / '404.html'),
        ('UBNAD Project', base_path / 'work' / 'ubnad' / 'index.html'),
        ('PhishGuard Project', base_path / 'work' / 'phishguard' / 'index.html'),
    ]
    
    # Validate HTML files
    print("📄 HTML Meta Tags Validation")
    print("-" * 70)
    for page_name, filepath in test_files:
        print(f"\n{page_name}:")
        results = validate_html_meta_tags(filepath)
        for result in results:
            print(f"  {result}")
    
    # Validate images
    print("\n")
    print("🖼️  Image Alt Text Validation")
    print("-" * 70)
    for page_name, filepath in test_files:
        print(f"\n{page_name}:")
        results = validate_images_have_alt(filepath)
        for result in results:
            print(f"  {result}")
    
    # Validate sitemap
    print("\n")
    print("🗺️  Sitemap Validation")
    print("-" * 70)
    sitemap_path = base_path / 'sitemap.xml'
    results = validate_sitemap(sitemap_path)
    for result in results:
        print(f"  {result}")
    
    # Validate robots.txt
    print("\n")
    print("🤖 Robots.txt Validation")
    print("-" * 70)
    robots_path = base_path / 'robots.txt'
    results = validate_robots_txt(robots_path)
    for result in results:
        print(f"  {result}")
    
    # Check for required files
    print("\n")
    print("📁 Required Files Check")
    print("-" * 70)
    required_files = [
        'sitemap.xml',
        'robots.txt',
        'seo-config.js',
        'SEO-GUIDE.md',
        'SEARCH-CONSOLE-SETUP.md',
        'social.png',
    ]
    
    for filename in required_files:
        filepath = base_path / filename
        if check_file_exists(filepath):
            print(f"  ✅ {filename}")
        else:
            print(f"  ❌ {filename} not found")
    
    # Recommendations
    print("\n")
    print("💡 Next Steps")
    print("-" * 70)
    print("  1. Update SITE_URL in seo-config.js with your production domain")
    print("  2. Update sitemap.xml URLs with production domain")
    print("  3. Update robots.txt Sitemap URL with production domain")
    print("  4. Add Google/Bing verification codes to index.html")
    print("  5. Deploy to GitHub Pages")
    print("  6. Test with Google Rich Results Test")
    print("  7. Submit sitemap to Google Search Console")
    print("  8. Submit sitemap to Bing Webmaster Tools")
    print()
    print("=" * 70)
    print("✅ Validation Complete!")
    print("=" * 70)


if __name__ == '__main__':
    main()
