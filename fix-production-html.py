#!/usr/bin/env python3
"""
Fix Production HTML Issues
- Remove ALL placeholder comments
- Remove old JSON-LD with relative URLs
- Ensure absolute URLs everywhere
- Clean up duplicate canonical tags
"""

import os
import re
from pathlib import Path

PRODUCTION_URL = "https://ayishik-gupta.vercel.app"
GOOGLE_VERIFICATION = 'zMl1zmcfjXwUV0dmoxYl2UbfYd49Mmi3ra8ohhnm-mE'


def clean_html_file(filepath):
    """Clean and fix HTML file"""
    print(f"Fixing: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # 1. Remove ALL placeholder comments (including blank lines around them)
    content = re.sub(
        r'\s*<!-- Verification Tags \(Placeholders\) -->\s*\n\s*\n\s*<!-- <meta name="[^"]*" content="YOUR_[^"]*"> -->\s*',
        '',
        content
    )
    
    # Also remove any standalone verification placeholders
    content = re.sub(
        r'\s*<!-- <meta name="google-site-verification" content="YOUR_GOOGLE_VERIFICATION_CODE"> -->\s*',
        '',
        content
    )
    content = re.sub(
        r'\s*<!-- <meta name="msvalidate\.01" content="YOUR_BING_VERIFICATION_CODE"> -->\s*',
        '',
        content
    )
    
    # 2. Remove old JSON-LD with relative URLs (the original one from Next.js)
    # This is the one that has url:"/" and image:"/images/..."
    content = re.sub(
        r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"Person","name":"Ayishik Gupta","url":"/","image":"/images/ayishik-hd\.webp"[^<]+</script>\s*',
        '',
        content
    )
    
    # 3. Remove duplicate canonical tags (keep only the one with production URL)
    # First, find if there's a duplicate
    canonical_matches = re.findall(r'<link rel="canonical"[^>]*>', content)
    if len(canonical_matches) > 1:
        # Remove the first occurrence (usually the old one)
        content = content.replace(canonical_matches[0], '', 1)
    
    # 4. Ensure the remaining canonical uses production URL
    content = re.sub(
        r'<link rel="canonical" href="[^"]*"',
        f'<link rel="canonical" href="{PRODUCTION_URL}/"',
        content,
        count=1
    )
    
    # 5. Fix any remaining relative URLs in JSON-LD
    content = re.sub(
        r'"url":\s*"/"',
        f'"url": "{PRODUCTION_URL}"',
        content
    )
    content = re.sub(
        r'"image":\s*"/images/',
        f'"image": "{PRODUCTION_URL}/images/',
        content
    )
    
    # 6. Ensure Google verification is present (should already be there, but double-check)
    if GOOGLE_VERIFICATION not in content:
        # Insert after charset
        content = content.replace(
            '<meta charSet="utf-8"/>',
            f'<meta charSet="utf-8"/>\n    <meta name="google-site-verification" content="{GOOGLE_VERIFICATION}" />',
            1
        )
    
    # Write only if changed
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✓ Fixed")
        return True
    else:
        print(f"  → No changes needed")
        return False


def main():
    """Main cleanup function"""
    base_path = Path(__file__).parent
    
    print("=" * 70)
    print("FIXING PRODUCTION HTML")
    print("=" * 70)
    print()
    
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
    
    fixed_count = 0
    for filepath in html_files:
        if filepath.exists():
            if clean_html_file(filepath):
                fixed_count += 1
        else:
            print(f"  ⚠️  Not found: {filepath}")
    
    print()
    print("=" * 70)
    print(f"✅ CLEANUP COMPLETE!")
    print("=" * 70)
    print(f"Fixed {fixed_count} files")
    print()
    print("Changes made:")
    print("  ✓ Removed ALL placeholder comments")
    print("  ✓ Removed old JSON-LD with relative URLs")
    print("  ✓ Fixed duplicate canonical tags")
    print("  ✓ Ensured absolute URLs in JSON-LD")
    print("  ✓ Verified Google verification tag present")
    print()
    print("Next: Commit and push to GitHub, then verify on Vercel")
    print("=" * 70)


if __name__ == '__main__':
    main()
