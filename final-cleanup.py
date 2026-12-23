#!/usr/bin/env python3
"""
Final cleanup - remove inline canonical from Next.js and keep only the SEO one
"""

import re
from pathlib import Path


def final_cleanup(filepath):
    """Remove inline canonical tags that come before the SEO section"""
    print(f"Final cleanup: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Find the position of "<!-- SEO Meta Tags -->"
    seo_comment_pos = content.find('<!-- SEO Meta Tags -->')
    
    if seo_comment_pos > 0:
        # Only process content before the SEO comment
        before_seo = content[:seo_comment_pos]
        after_seo = content[seo_comment_pos:]
        
        # Remove any canonical tag in the before_seo section
        # but keep them in after_seo
        before_seo_cleaned = re.sub(
            r'<link rel="canonical" href="[^"]*"/>',
            '',
            before_seo
        )
        
        content = before_seo_cleaned + after_seo
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✓ Removed inline canonical")
        return True
    else:
        print(f"  → No changes needed")
        return False


def main():
    base_path = Path(__file__).parent
    
    print("=" * 70)
    print("FINAL HTML CLEANUP")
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
            if final_cleanup(filepath):
                fixed_count += 1
    
    print()
    print("=" * 70)
    print(f"✅ FINAL CLEANUP COMPLETE!")
    print("=" * 70)
    print(f"Cleaned {fixed_count} files")
    print()


if __name__ == '__main__':
    main()
