#!/usr/bin/env python3
"""
Update all URLs to production domain and add Google verification
"""

import os
import re
from pathlib import Path

# Production configuration
PRODUCTION_URL = "https://ayishik-gupta.vercel.app"
GOOGLE_VERIFICATION = 'zMl1zmcfjXwUV0dmoxYl2UbfYd49Mmi3ra8ohhnm-mE'

# Old URLs to replace
OLD_URLS = [
    'https://agharsh2607.github.io/ayishik-portfolio',
    'https://ayishikgupta.com',
]


def update_sitemap(filepath):
    """Update sitemap.xml with production URLs"""
    print(f"Updating sitemap: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace all old URLs
    for old_url in OLD_URLS:
        content = content.replace(old_url, PRODUCTION_URL)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ Sitemap updated with {PRODUCTION_URL}")


def add_google_verification(filepath):
    """Add Google verification meta tag to HTML file"""
    print(f"Updating HTML: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if verification tag already exists
    if 'google-site-verification' in content and GOOGLE_VERIFICATION in content:
        print(f"  → Already has correct verification tag")
        return
    
    # Remove existing verification placeholder or old tag
    content = re.sub(
        r'<!-- <meta name="google-site-verification"[^>]*> -->',
        '',
        content
    )
    content = re.sub(
        r'<meta name="google-site-verification"[^>]*>',
        '',
        content
    )
    
    # Add new verification tag after charset
    verification_tag = f'<meta name="google-site-verification" content="{GOOGLE_VERIFICATION}" />'
    
    # Insert after charset or viewport
    if '<meta name="viewport"' in content:
        content = content.replace(
            '<meta name="viewport"',
            f'{verification_tag}\n    <meta name="viewport"',
            1
        )
    elif '<meta charSet="utf-8"/>' in content:
        content = content.replace(
            '<meta charSet="utf-8"/>',
            f'<meta charSet="utf-8"/>\n    {verification_tag}',
            1
        )
    
    # Update all URLs to production
    for old_url in OLD_URLS:
        content = content.replace(old_url, PRODUCTION_URL)
    
    # Also update relative canonical URLs
    content = re.sub(
        r'<link rel="canonical" href="/"',
        f'<link rel="canonical" href="{PRODUCTION_URL}/"',
        content
    )
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"  ✓ Added Google verification tag")
    print(f"  ✓ Updated URLs to {PRODUCTION_URL}")


def main():
    """Main update function"""
    base_path = Path(__file__).parent
    
    print("=" * 70)
    print("UPDATING TO PRODUCTION CONFIGURATION")
    print("=" * 70)
    print(f"Production URL: {PRODUCTION_URL}")
    print(f"Google Verification: {GOOGLE_VERIFICATION}")
    print()
    
    # Update sitemap
    print("1. Updating sitemap.xml")
    print("-" * 70)
    sitemap_path = base_path / 'sitemap.xml'
    if sitemap_path.exists():
        update_sitemap(sitemap_path)
    else:
        print("  ⚠️  sitemap.xml not found")
    print()
    
    # Update HTML files
    print("2. Updating HTML files with verification tag")
    print("-" * 70)
    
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
    
    updated_count = 0
    for filepath in html_files:
        if filepath.exists():
            add_google_verification(filepath)
            updated_count += 1
        else:
            print(f"  ⚠️  Not found: {filepath}")
    
    print()
    print("=" * 70)
    print(f"✅ UPDATE COMPLETE!")
    print("=" * 70)
    print(f"Updated {updated_count} HTML files")
    print(f"Production URL: {PRODUCTION_URL}")
    print(f"Google Verification Tag: Added")
    print()
    print("Next steps:")
    print("1. Commit and push changes")
    print("2. Deploy to Vercel")
    print("3. Verify at Google Search Console")
    print("4. Submit sitemap: {PRODUCTION_URL}/sitemap.xml")
    print("=" * 70)


if __name__ == '__main__':
    main()
