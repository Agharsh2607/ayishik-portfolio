/**
 * SEO Configuration
 * Centralized configuration for all SEO-related URLs and metadata
 * Update SITE_URL when deploying to production
 */

const SEO_CONFIG = {
  // UPDATE THIS WITH YOUR PRODUCTION DOMAIN
  SITE_URL: 'https://agharsh2607.github.io/ayishik-portfolio',
  
  // Site Information
  SITE_NAME: 'Ayishik Gupta Portfolio',
  AUTHOR: 'Ayishik Gupta',
  
  // Meta Information
  TITLE: 'Ayishik Gupta | Cybersecurity & Software Developer',
  DESCRIPTION: 'Explore Ayishik Gupta\'s professional portfolio, cybersecurity projects, software development skills, certifications and technical achievements. B.Tech CSE Cybersecurity student at SRMIST.',
  KEYWORDS: 'Ayishik Gupta, Cybersecurity Portfolio, Software Developer, SRMIST, GitHub Projects, Network Security, Python Developer, Full Stack Developer, Phishing Detection, Web Development',
  
  // Social Media
  TWITTER_HANDLE: '@ayishikgupta',
  
  // Images
  SOCIAL_IMAGE: '/social.png',
  PROFILE_IMAGE: '/images/ayishik-hd.webp',
  
  // Profiles
  GITHUB: 'https://github.com/Agharsh2607',
  LINKEDIN: 'https://www.linkedin.com/in/ayishikgupta/',
  EMAIL: 'oyisikkrgupta@gmail.com',
  
  // Location
  LOCATION: 'Chennai, India',
  UNIVERSITY: 'SRM Institute of Science and Technology',
  
  // Search Console Verification (Add your verification codes here)
  GOOGLE_SITE_VERIFICATION: '', // Add Google Search Console verification code
  BING_SITE_VERIFICATION: '', // Add Bing Webmaster Tools verification code
};

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
  module.exports = SEO_CONFIG;
}
