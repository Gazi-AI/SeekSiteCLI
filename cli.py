"""
SeekSite Configuration
"""

import os

# Ollama API
OLLAMA_API_URL = "http://localhost:11434/api/chat"
OLLAMA_MODELS_URL = "http://localhost:11434/api/tags"
DEFAULT_MODEL = "llama3"

# Generation Settings
MAX_TOKENS = 100000
TEMPERATURE = 0.7
# Long timeout for large local models
STREAM_TIMEOUT = 300

# Server Settings
HOST = "0.0.0.0"
PORT = 5000
DEBUG = True

# Conversation
MAX_HISTORY_MESSAGES = 10


"""
SeekSite Design DNA Engine
==========================
The secret sauce that makes even weak LLMs produce stunning websites.

Problem: Small models can code but they CAN'T IMAGINE beautiful designs.
Solution: We give them complete, pre-built CSS component code so they only 
need to assemble pieces and fill in content - zero imagination required.

This module provides ready-made HTML+CSS snippets for every section of a website.
The model's job becomes: pick components, fill text, customize colors.
"""

# ============================================================
# COLOR PALETTES - Curated, harmonious color systems
# ============================================================
COLOR_PALETTES = {
    "tech": {
        "name": "Tech / Modern",
        "keywords": ["teknoloji", "tech", "startup", "saas", "yazilim", "software", "app", "uygulama", "dijital", "digital", "ai", "yapay zeka"],
        "primary": "#6366f1",
        "secondary": "#8b5cf6",
        "accent": "#a78bfa",
        "bg_dark": "#0f172a",
        "bg_card": "#1e293b",
        "bg_gradient": "linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%)",
        "hero_gradient": "linear-gradient(135deg, #6366f1, #8b5cf6, #a78bfa)",
        "text_gradient": "linear-gradient(135deg, #6366f1, #ec4899)",
    },
    "nature": {
        "name": "Nature / Health",
        "keywords": ["saglik", "health", "doga", "nature", "organik", "organic", "yesil", "green", "spa", "wellness", "fitness", "spor", "gym"],
        "primary": "#10b981",
        "secondary": "#059669",
        "accent": "#34d399",
        "bg_dark": "#022c22",
        "bg_card": "#064e3b",
        "bg_gradient": "linear-gradient(135deg, #022c22 0%, #064e3b 50%, #065f46 100%)",
        "hero_gradient": "linear-gradient(135deg, #10b981, #059669, #34d399)",
        "text_gradient": "linear-gradient(135deg, #10b981, #6ee7b7)",
    },
    "creative": {
        "name": "Creative / Art",
        "keywords": ["sanat", "art", "yaratici", "creative", "tasarim", "design", "fotograf", "photo", "muzik", "music", "galeri", "portfolio"],
        "primary": "#f43f5e",
        "secondary": "#ec4899",
        "accent": "#fb7185",
        "bg_dark": "#1e1b4b",
        "bg_card": "#312e81",
        "bg_gradient": "linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #4c1d95 100%)",
        "hero_gradient": "linear-gradient(135deg, #f43f5e, #ec4899, #a855f7)",
        "text_gradient": "linear-gradient(135deg, #f43f5e, #ec4899)",
    },
    "business": {
        "name": "Business / Professional",
        "keywords": ["is", "business", "kurumsal", "corporate", "profesyonel", "professional", "danismanlik", "consulting", "hukuk", "law", "finans", "finance"],
        "primary": "#3b82f6",
        "secondary": "#2563eb",
        "accent": "#60a5fa",
        "bg_dark": "#0f172a",
        "bg_card": "#1e293b",
        "bg_gradient": "linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0c4a6e 100%)",
        "hero_gradient": "linear-gradient(135deg, #3b82f6, #2563eb, #1d4ed8)",
        "text_gradient": "linear-gradient(135deg, #3b82f6, #06b6d4)",
    },
    "warm": {
        "name": "Warm / Food",
        "keywords": ["yemek", "food", "restoran", "restaurant", "kafe", "cafe", "kahve", "coffee", "pizza", "burger", "pasta", "tatli", "firinci", "bakery"],
        "primary": "#f59e0b",
        "secondary": "#d97706",
        "accent": "#fbbf24",
        "bg_dark": "#1c1917",
        "bg_card": "#292524",
        "bg_gradient": "linear-gradient(135deg, #1c1917 0%, #292524 50%, #451a03 100%)",
        "hero_gradient": "linear-gradient(135deg, #f59e0b, #d97706, #b45309)",
        "text_gradient": "linear-gradient(135deg, #f59e0b, #ef4444)",
    },
    "elegant": {
        "name": "Elegant / Luxury",
        "keywords": ["luks", "luxury", "elegant", "otel", "hotel", "moda", "fashion", "guzellik", "beauty", "dugun", "wedding", "premium"],
        "primary": "#d4af37",
        "secondary": "#b8860b",
        "accent": "#f0d060",
        "bg_dark": "#0a0a0a",
        "bg_card": "#1a1a1a",
        "bg_gradient": "linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #2d2d2d 100%)",
        "hero_gradient": "linear-gradient(135deg, #d4af37, #b8860b, #8b6914)",
        "text_gradient": "linear-gradient(135deg, #d4af37, #f0d060)",
    },
    "education": {
        "name": "Education / Learning",
        "keywords": ["egitim", "education", "kurs", "course", "okul", "school", "universite", "ogren", "learn", "akademi", "academy"],
        "primary": "#8b5cf6",
        "secondary": "#7c3aed",
        "accent": "#a78bfa",
        "bg_dark": "#0f172a",
        "bg_card": "#1e293b",
        "bg_gradient": "linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #2e1065 100%)",
        "hero_gradient": "linear-gradient(135deg, #8b5cf6, #7c3aed, #6d28d9)",
        "text_gradient": "linear-gradient(135deg, #8b5cf6, #ec4899)",
    },
}

# ============================================================
# DESIGN DNA - Pre-built CSS component code
# These are COMPLETE, TESTED CSS/HTML patterns that the model
# can drop in directly. No imagination needed!
# ============================================================

DNA_NAVBAR = """
/* ===== NAVBAR DNA ===== */
nav {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 1000;
    padding: 1rem 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(15, 23, 42, 0.8);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(255,255,255,0.05);
    transition: all 0.3s ease;
}
nav.scrolled {
    padding: 0.7rem 2rem;
    background: rgba(15, 23, 42, 0.95);
    box-shadow: 0 4px 30px rgba(0,0,0,0.3);
}
nav .logo {
    font-size: 1.5rem;
    font-weight: 800;
    background: {text_gradient};
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.02em;
}
nav .nav-links {
    display: flex;
    align-items: center;
    gap: 2rem;
    list-style: none;
}
nav .nav-links a {
    color: #94a3b8;
    text-decoration: none;
    font-weight: 500;
    font-size: 0.9rem;
    transition: color 0.3s ease;
    position: relative;
}
nav .nav-links a::after {
    content: '';
    position: absolute;
    bottom: -4px;
    left: 0;
    width: 0;
    height: 2px;
    background: {primary};
    transition: width 0.3s ease;
    border-radius: 1px;
}
nav .nav-links a:hover { color: #f1f5f9; }
nav .nav-links a:hover::after { width: 100%; }
nav .cta-btn {
    padding: 0.6rem 1.5rem;
    background: {hero_gradient};
    color: white;
    border: none;
    border-radius: 50px;
    font-weight: 600;
    font-size: 0.85rem;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
}
nav .cta-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 25px rgba(99, 102, 241, 0.5);
}
.hamburger {
    display: none;
    flex-direction: column;
    gap: 5px;
    cursor: pointer;
    background: none;
    border: none;
    padding: 5px;
}
.hamburger span {
    width: 25px;
    height: 2px;
    background: #e2e8f0;
    border-radius: 2px;
    transition: all 0.3s ease;
}
@media (max-width: 768px) {
    .hamburger { display: flex; }
    nav .nav-links {
        position: fixed;
        top: 0;
        right: -100%;
        width: 70%;
        height: 100vh;
        background: {bg_dark};
        flex-direction: column;
        justify-content: center;
        align-items: center;
        transition: right 0.3s ease;
        box-shadow: -10px 0 30px rgba(0,0,0,0.5);
    }
    nav .nav-links.active { right: 0; }
    nav .nav-links a { font-size: 1.2rem; }
}
"""

DNA_HERO = """
/* ===== HERO SECTION DNA ===== */
.hero {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 8rem 2rem 4rem;
    position: relative;
    overflow: hidden;
    background: {bg_gradient};
}
.hero::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle at 30% 50%, rgba({primary_rgb}, 0.15) 0%, transparent 50%),
                radial-gradient(circle at 70% 80%, rgba({secondary_rgb}, 0.1) 0%, transparent 50%);
    animation: heroShift 15s ease-in-out infinite alternate;
}
@keyframes heroShift {
    0% { transform: translate(0, 0) rotate(0deg); }
    100% { transform: translate(-30px, 20px) rotate(3deg); }
}
.hero-content {
    position: relative;
    z-index: 2;
    max-width: 800px;
    margin: 0 auto;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 0.4rem 1rem;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 50px;
    font-size: 0.8rem;
    color: {accent};
    margin-bottom: 1.5rem;
    backdrop-filter: blur(10px);
}
.hero h1 {
    font-size: clamp(2.5rem, 6vw, 4.5rem);
    font-weight: 900;
    line-height: 1.1;
    margin-bottom: 1.5rem;
    letter-spacing: -0.03em;
    color: #f1f5f9;
}
.hero h1 span {
    background: {text_gradient};
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p {
    font-size: clamp(1rem, 2vw, 1.25rem);
    color: #94a3b8;
    line-height: 1.7;
    max-width: 600px;
    margin: 0 auto 2.5rem;
}
.hero-buttons {
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
}
.btn-primary {
    padding: 0.9rem 2.2rem;
    background: {hero_gradient};
    color: white;
    border: none;
    border-radius: 50px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 20px rgba({primary_rgb}, 0.4);
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 8px;
}
.btn-primary:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 30px rgba({primary_rgb}, 0.6);
}
.btn-secondary {
    padding: 0.9rem 2.2rem;
    background: transparent;
    color: #e2e8f0;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 50px;
    font-weight: 600;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    backdrop-filter: blur(10px);
}
.btn-secondary:hover {
    background: rgba(255,255,255,0.05);
    border-color: rgba(255,255,255,0.3);
    transform: translateY(-2px);
}
"""

DNA_FEATURES = """
/* ===== FEATURES DNA ===== */
.features {
    padding: 6rem 2rem;
    background: {bg_dark};
    position: relative;
}
.section-header {
    text-align: center;
    max-width: 600px;
    margin: 0 auto 4rem;
}
.section-tag {
    display: inline-block;
    padding: 0.3rem 1rem;
    background: rgba({primary_rgb}, 0.1);
    border: 1px solid rgba({primary_rgb}, 0.2);
    border-radius: 50px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: {primary};
    margin-bottom: 1rem;
}
.section-header h2 {
    font-size: clamp(1.8rem, 4vw, 2.5rem);
    font-weight: 800;
    color: #f1f5f9;
    margin-bottom: 1rem;
    letter-spacing: -0.02em;
}
.section-header p {
    color: #94a3b8;
    font-size: 1rem;
    line-height: 1.7;
}
.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1.5rem;
    max-width: 1200px;
    margin: 0 auto;
}
.feature-card {
    padding: 2rem;
    background: {bg_card};
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 16px;
    transition: all 0.4s ease;
    position: relative;
    overflow: hidden;
}
.feature-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: {hero_gradient};
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.4s ease;
}
.feature-card:hover {
    transform: translateY(-5px);
    border-color: rgba({primary_rgb}, 0.2);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3), 0 0 30px rgba({primary_rgb}, 0.05);
}
.feature-card:hover::before {
    transform: scaleX(1);
}
.feature-icon {
    width: 50px;
    height: 50px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    background: rgba({primary_rgb}, 0.1);
    color: {primary};
    font-size: 1.3rem;
    margin-bottom: 1.2rem;
    transition: all 0.3s ease;
}
.feature-card:hover .feature-icon {
    background: {hero_gradient};
    color: white;
    transform: scale(1.1) rotate(5deg);
}
.feature-card h3 {
    font-size: 1.15rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 0.7rem;
}
.feature-card p {
    color: #94a3b8;
    font-size: 0.9rem;
    line-height: 1.7;
}
"""

DNA_STATS = """
/* ===== STATS/COUNTER DNA ===== */
.stats {
    padding: 4rem 2rem;
    background: linear-gradient(135deg, rgba({primary_rgb}, 0.05), rgba({secondary_rgb}, 0.05));
    border-top: 1px solid rgba(255,255,255,0.03);
    border-bottom: 1px solid rgba(255,255,255,0.03);
}
.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 2rem;
    max-width: 1000px;
    margin: 0 auto;
    text-align: center;
}
.stat-item h3 {
    font-size: 2.5rem;
    font-weight: 900;
    background: {text_gradient};
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
}
.stat-item p {
    color: #94a3b8;
    font-size: 0.9rem;
    font-weight: 500;
}
"""

DNA_PRICING = """
/* ===== PRICING DNA ===== */
.pricing {
    padding: 6rem 2rem;
    background: {bg_dark};
}
.pricing-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1.5rem;
    max-width: 1000px;
    margin: 0 auto;
}
.price-card {
    padding: 2.5rem 2rem;
    background: {bg_card};
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 20px;
    text-align: center;
    transition: all 0.4s ease;
    position: relative;
}
.price-card.featured {
    border-color: {primary};
    background: linear-gradient(180deg, rgba({primary_rgb}, 0.1) 0%, {bg_card} 100%);
    transform: scale(1.05);
}
.price-card.featured::before {
    content: 'Populer';
    position: absolute;
    top: -12px;
    left: 50%;
    transform: translateX(-50%);
    padding: 0.3rem 1.5rem;
    background: {hero_gradient};
    color: white;
    border-radius: 50px;
    font-size: 0.75rem;
    font-weight: 700;
}
.price-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
}
.price-card.featured:hover {
    transform: scale(1.05) translateY(-5px);
}
.price-card h3 {
    font-size: 1.2rem;
    color: #94a3b8;
    margin-bottom: 1rem;
    font-weight: 600;
}
.price {
    font-size: 3rem;
    font-weight: 900;
    color: #f1f5f9;
    margin-bottom: 0.5rem;
}
.price span { font-size: 1rem; font-weight: 400; color: #64748b; }
.price-features {
    list-style: none;
    margin: 2rem 0;
    display: flex;
    flex-direction: column;
    gap: 0.8rem;
}
.price-features li {
    color: #94a3b8;
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 0.9rem;
}
.price-features li i { color: {accent}; }
.price-card .btn-primary {
    width: 100%;
    justify-content: center;
}
"""

DNA_TESTIMONIALS = """
/* ===== TESTIMONIALS DNA ===== */
.testimonials {
    padding: 6rem 2rem;
    background: {bg_gradient};
}
.testimonials-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
    gap: 1.5rem;
    max-width: 1200px;
    margin: 0 auto;
}
.testimonial-card {
    padding: 2rem;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 16px;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}
.testimonial-card:hover {
    transform: translateY(-5px);
    border-color: rgba({primary_rgb}, 0.3);
}
.testimonial-stars {
    color: #fbbf24;
    margin-bottom: 1rem;
    font-size: 0.9rem;
}
.testimonial-card blockquote {
    color: #cbd5e1;
    font-size: 0.95rem;
    line-height: 1.7;
    margin-bottom: 1.5rem;
    font-style: italic;
}
.testimonial-author {
    display: flex;
    align-items: center;
    gap: 12px;
}
.testimonial-avatar {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: {hero_gradient};
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-weight: 700;
    font-size: 1rem;
}
.testimonial-info h4 { color: #f1f5f9; font-size: 0.9rem; font-weight: 600; }
.testimonial-info p { color: #64748b; font-size: 0.8rem; }
"""

DNA_CONTACT = """
/* ===== CONTACT FORM DNA ===== */
.contact {
    padding: 6rem 2rem;
    background: {bg_dark};
}
.contact-wrapper {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3rem;
    max-width: 1100px;
    margin: 0 auto;
}
@media (max-width: 768px) {
    .contact-wrapper { grid-template-columns: 1fr; }
}
.contact-info h2 {
    font-size: 2rem;
    font-weight: 800;
    color: #f1f5f9;
    margin-bottom: 1rem;
}
.contact-info p {
    color: #94a3b8;
    line-height: 1.7;
    margin-bottom: 2rem;
}
.contact-details {
    display: flex;
    flex-direction: column;
    gap: 1.2rem;
}
.contact-item {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #cbd5e1;
}
.contact-item i {
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 10px;
    background: rgba({primary_rgb}, 0.1);
    color: {primary};
}
.contact-form {
    display: flex;
    flex-direction: column;
    gap: 1rem;
}
.form-group { display: flex; flex-direction: column; gap: 0.3rem; }
.form-group label {
    font-size: 0.8rem;
    font-weight: 600;
    color: #94a3b8;
}
.form-group input,
.form-group textarea {
    padding: 0.8rem 1rem;
    background: {bg_card};
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    color: #f1f5f9;
    font-family: inherit;
    font-size: 0.9rem;
    transition: all 0.3s ease;
    outline: none;
}
.form-group input:focus,
.form-group textarea:focus {
    border-color: {primary};
    box-shadow: 0 0 0 3px rgba({primary_rgb}, 0.1);
}
.form-group textarea { resize: vertical; min-height: 120px; }
"""

DNA_FOOTER = """
/* ===== FOOTER DNA ===== */
footer {
    padding: 4rem 2rem 2rem;
    background: {bg_card};
    border-top: 1px solid rgba(255,255,255,0.05);
}
.footer-grid {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1fr;
    gap: 2rem;
    max-width: 1200px;
    margin: 0 auto;
}
@media (max-width: 768px) {
    .footer-grid { grid-template-columns: 1fr 1fr; }
}
.footer-brand .logo {
    font-size: 1.3rem;
    font-weight: 800;
    background: {text_gradient};
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.8rem;
    display: inline-block;
}
.footer-brand p {
    color: #64748b;
    font-size: 0.85rem;
    line-height: 1.7;
    margin-bottom: 1.2rem;
}
.footer-social {
    display: flex;
    gap: 10px;
}
.footer-social a {
    width: 36px;
    height: 36px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 8px;
    background: rgba(255,255,255,0.05);
    color: #94a3b8;
    transition: all 0.3s ease;
    text-decoration: none;
}
.footer-social a:hover {
    background: {primary};
    color: white;
    transform: translateY(-3px);
}
.footer-col h4 {
    color: #f1f5f9;
    font-size: 0.9rem;
    margin-bottom: 1rem;
    font-weight: 700;
}
.footer-col a {
    display: block;
    color: #64748b;
    text-decoration: none;
    font-size: 0.85rem;
    padding: 0.3rem 0;
    transition: color 0.3s ease;
}
.footer-col a:hover { color: {accent}; }
.footer-bottom {
    text-align: center;
    padding-top: 2rem;
    margin-top: 3rem;
    border-top: 1px solid rgba(255,255,255,0.05);
    color: #475569;
    font-size: 0.8rem;
    max-width: 1200px;
    margin-left: auto;
    margin-right: auto;
}
"""

DNA_BASE = """
/* ===== BASE DNA ===== */
* { margin: 0; padding: 0; box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background: {bg_dark};
    color: #e2e8f0;
    overflow-x: hidden;
    line-height: 1.6;
}
a { color: inherit; text-decoration: none; }
img { max-width: 100%; height: auto; border-radius: 12px; }
.container { max-width: 1200px; margin: 0 auto; padding: 0 2rem; }
section { position: relative; padding: 6rem 0; }

/* Core Component Resets for Weaker Models */
h1, h2, h3, h4 { color: #f1f5f9; margin-bottom: 1rem; line-height: 1.2; }
p { margin-bottom: 1.5rem; color: #94a3b8; }
button, .btn { 
    display: inline-flex; 
    align-items: center; 
    gap: 8px; 
    padding: 0.8rem 1.8rem; 
    border-radius: 50px; 
    font-weight: 600; 
    cursor: pointer; 
    transition: all 0.3s ease;
    border: none;
}
input, textarea {
    width: 100%;
    padding: 0.8rem 1rem;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px;
    color: white;
    margin-bottom: 1rem;
}

/* Smooth section transitions */
section + section { border-top: 1px solid rgba(255,255,255,0.03); }

/* Utility animations */
[data-aos] { transition-property: transform, opacity; }
"""


def hex_to_rgb(hex_color):
    """Convert hex color to comma-separated RGB string"""
    hex_color = hex_color.lstrip('#')
    return f"{int(hex_color[0:2], 16)}, {int(hex_color[2:4], 16)}, {int(hex_color[4:6], 16)}"


def detect_category(prompt):
    """Detect website category from user prompt"""
    prompt_lower = prompt.lower()
    
    # Remove Turkish characters for matching
    replacements = {'ı': 'i', 'ö': 'o', 'ü': 'u', 'ş': 's', 'ç': 'c', 'ğ': 'g'}
    for old, new in replacements.items():
        prompt_lower = prompt_lower.replace(old, new)
    
    best_match = "tech"  # default
    best_score = 0
    
    for key, palette in COLOR_PALETTES.items():
        score = 0
        for keyword in palette["keywords"]:
            keyword_normalized = keyword
            for old, new in replacements.items():
                keyword_normalized = keyword_normalized.replace(old, new)
            if keyword_normalized in prompt_lower:
                score += 1
        if score > best_score:
            best_score = score
            best_match = key
    
    return best_match


def build_design_dna(prompt):
    """
    Build complete Design DNA for the given prompt.
    Returns ready-to-use CSS code and palette info that gets injected
    into the system prompt, so the model doesn't need to imagine anything.
    """
    category = detect_category(prompt)
    palette = COLOR_PALETTES[category]
    
    # Compute RGB values
    primary_rgb = hex_to_rgb(palette["primary"])
    secondary_rgb = hex_to_rgb(palette["secondary"])
    
    # Build replacement dict
    replacements = {
        "{primary}": palette["primary"],
        "{secondary}": palette["secondary"],
        "{accent}": palette["accent"],
        "{bg_dark}": palette["bg_dark"],
        "{bg_card}": palette["bg_card"],
        "{bg_gradient}": palette["bg_gradient"],
        "{hero_gradient}": palette["hero_gradient"],
        "{text_gradient}": palette["text_gradient"],
        "{primary_rgb}": primary_rgb,
        "{secondary_rgb}": secondary_rgb,
    }
    
    # Assemble all DNA components
    components = [
        DNA_BASE,
        DNA_NAVBAR,
        DNA_HERO,
        DNA_FEATURES,
        DNA_STATS,
        DNA_PRICING,
        DNA_TESTIMONIALS,
        DNA_CONTACT,
        DNA_FOOTER,
    ]
    
    full_css = ""
    for component in components:
        css = component
        for key, value in replacements.items():
            css = css.replace(key, value)
        full_css += css + "\n"
    
    return {
        "category": category,
        "palette": palette,
        "css": full_css,
        "primary_rgb": primary_rgb,
        "secondary_rgb": secondary_rgb,
    }


"""
SeekSite Prompt Enhancer v3
============================
- Enforces NO FRAMEWORKS (Anti-Bootstrap)
- Injects Pollinations AI Images for realism
- Hardens DNA class usage
"""


# Updated template with IMAGE support and NO-FRAMEWORK enforcement
TEMPLATE_HTML = """<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{TITLE}}</title>
<!-- CSS otomatik olarak bu araya enjekte edilecektir. <style> etiketi açmaya gerek yoktur. -->
</head>
<body>
<!-- ÖNEMLİ: Sadece <body> içindeki içeriği yaz. <nav> ile başla. -->
"""

def build_system_prompt(design_dna):
    palette = design_dna["palette"]
    template = TEMPLATE_HTML.format(
        primary=palette['primary'],
        secondary=palette['secondary'],
        accent=palette['accent'],
        bg_dark=palette['bg_dark'],
        bg_card=palette['bg_card']
    )
    
    return f'''## CONTENT GUIDELINES:
1. SAKIN BOOTSTRAP VEYA TAILWIND KULLANMA. Sadece saf HTML yaz.
2. Sadece verilen DNA CSS sınıflarını kullan. Bu sınıflar (.hero, .feature-card, .btn-primary) arka planda tanımlıdır.
3. GÖRSELLER: <img src="https://picsum.photos/seed/{{word}}/1200/800" alt="{{desc}}"> formatını kullan. (Flux kaldırıldı)
4. METİNLER: Profesyonel ve ikna edici Türkçe metinler yaz.

## YOUR JOB:
Aşağıdaki yapıyı takip ederek <body> içeriğini oluştur. Gemma gibi modeller için bu yapı ZORUNLUDUR:

- <nav>: .logo (isim), .nav-links (ul>li>a), .cta-btn (button) sınıflarını kullan.
- <section class="hero">: .container > .hero-content > h1 (gradient için <span> kullan), p, .hero-buttons (.btn-primary, .btn-secondary)
- <section class="features">: .container > .section-header (.section-tag, h2, p), .features-grid > .feature-card (.feature-icon, h3, p)
- <section class="stats">: .container > .stats-grid > .stat-item (h3, p)
- <section class="pricing">: .container > .pricing-grid > .price-card (h3, .price, .price-features, .btn-primary)
- <footer>: .container > .footer-grid, .footer-bottom

## WORKING TEMPLATE:
{template}

## OUTPUT RULE:
Sadece <body> içeriğini ve kapanış etiketlerini yaz. Başka açıklama ekleme."""

## MANDATORY JS (APPEND TO BODY):
<script>
window.addEventListener('scroll',()=>{{const n=document.querySelector('nav');if(n)n.classList.toggle('scrolled',window.scrollY>50)}});
(function(){{
    const hb=document.querySelector('.hamburger'),nl=document.querySelector('.nav-links');
    if(hb)hb.addEventListener('click',()=>nl.classList.toggle('active'));
}})();
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',function(e){{e.preventDefault();const t=document.querySelector(this.getAttribute('href'));if(t)t.scrollIntoView({{behavior:'smooth'}})}}));
</script>
</body>
</html>

Output only the body content and closing tags.'''

def enhance_prompt(user_prompt, existing_code=None, conversation_history=None):
    import re
    messages = []
    if existing_code:
        # Strip CSS to save thousands of tokens; the LLM doesn't need to modify it anyway
        existing_code_no_style = re.sub(r'<style>.*?</style>', '<!-- SYSTEM AUTO-INJECTED CSS -->', existing_code, flags=re.DOTALL | re.IGNORECASE)
        messages.append({"role": "system", "content": f"Modify this code. Output COMPLETE HTML. DO NOT write <style> tags, they are injected by the system automatically.\n\nCODE:\n{existing_code_no_style}"})
        if conversation_history: messages.extend(conversation_history[-4:])
        messages.append({"role": "user", "content": user_prompt})
    else:
        dna = build_design_dna(user_prompt)
        messages.append({"role": "system", "content": build_system_prompt(dna)})
        if conversation_history: messages.extend(conversation_history[-4:])
        messages.append({"role": "user", "content": f"Create a website about: {user_prompt}. Start with <nav>."})
    return messages

def get_enhancement_prompt(enhancement_type):
    prompts = {
        'dark_mode': 'Add dark mode toggle.',
        'animations': 'Add CSS animations.',
        'modern_ui': 'Add glassmorphism.',
    }
    return prompts.get(enhancement_type, enhancement_type)


"""
SeekSite Code Postprocessor (v4)
================================
- Strips Pollinations AI ads/promotions from generated code
- Wraps incomplete content in Design DNA templates
- Fixes CSS syntax errors and structural breaks
"""

import re


def strip_pollinations_ads(code):
    """Remove Pollinations AI promotional text that gets injected into responses"""
    if not code:
        return code
    
    cleaned = code
    
    # Pattern 1: Full ad block with markdown formatting
    # ---\n**Support Pollinations.AI:**\n---\n🌸 **Ad** 🌸\nPowered by...
    cleaned = re.sub(
        r'-{2,}\s*\n?\s*\*{0,2}\s*Support Pollinations\.AI.*?keep AI accessible for everyone\.?\s*',
        '', cleaned, flags=re.DOTALL | re.IGNORECASE
    )
    
    # Pattern 2: Just the ad line
    cleaned = re.sub(
        r'🌸.*?Ad.*?🌸.*?\n?',
        '', cleaned, flags=re.DOTALL
    )
    
    # Pattern 3: Powered by line with link
    cleaned = re.sub(
        r'Powered by Pollinations\.AI.*?(?:accessible for everyone|pollinations\.ai/redirect/kofi\))\.?\s*',
        '', cleaned, flags=re.DOTALL | re.IGNORECASE
    )
    
    # Pattern 4: Support mission link
    cleaned = re.sub(
        r'\[Support our mission\]\(https?://pollinations\.ai[^\)]*\)[^\n]*',
        '', cleaned, flags=re.IGNORECASE
    )
    
    # Pattern 5: Standalone --- separators that were part of the ad (3+ dashes on their own line)
    # Only remove if they're clearly ad artifacts (consecutive ---)
    cleaned = re.sub(r'\n-{3,}\s*\n-{3,}\s*\n', '\n', cleaned)
    
    # Pattern 6: Any remaining pollinations references in non-code context
    cleaned = re.sub(
        r'\*{0,2}Support Pollinations\.AI:?\*{0,2}',
        '', cleaned, flags=re.IGNORECASE
    )
    
    # Clean up leftover empty lines from ad removal
    cleaned = re.sub(r'\n{4,}', '\n\n', cleaned)
    
    return cleaned


def clean_generated_code(code):
    """Clean LLM output: remove markdown wrappers and Pollinations ads"""
    if not code or not code.strip():
        return ""
    
    cleaned = code
    
    # Strip Pollinations ads FIRST
    cleaned = strip_pollinations_ads(cleaned)
    
    # Remove markdown code fences
    cleaned = re.sub(r'```(?:html?|css|javascript|js)?\s*\n?', '', cleaned)
    cleaned = re.sub(r'\n?```\s*$', '', cleaned)
    
    # Aggressive Chat Stripping: Remove common conversational prefixes and confusion messages
    chat_garbage = [
        r'^(?:I\'?m sorry|Sure|Here is|Certainly|Of course|I am not sure|Could you provide|I apologize|My apologies).*?(?=<!DOCTYPE|<html|<nav|<section|<div|<header|<footer|<style)',
        r'^(?:I\'?m sorry|I don\'?t have|Please provide|I need the exact|I am not sure what code).*?(?:\n|<|$)',
        r'^(?:Here is the remaining|Continuing from).*?[:\n]',
        # If the entire block is just I'm sorry / I'm not sure text (no tags)
        r'^(?:I\'?m sorry|I am not sure|I apologize).*?$'
    ]
    
    for pattern in chat_garbage:
        cleaned = re.sub(pattern, '', cleaned, flags=re.DOTALL | re.IGNORECASE)
    
    # If the code starts with a quote followed by chat-like text, strip it
    if cleaned.startswith('"') or cleaned.startswith("'"):
        cleaned = re.sub(r'^["\'].*?["\']\s*', '', cleaned, flags=re.DOTALL)

    return cleaned.strip()


def auto_fix_html(code, user_prompt=""):
    """
    Intelligent wrapper. If the model didn't provide a full HTML,
    wrap the content in our 'Design DNA' template.
    """
    if not code or not code.strip():
        return code

    # If it already contains HTML skeleton tags (even if partial), just apply structural fixes.
    # We DO NOT want to wrap it inside another <body> tag and cause nested HTML syntax errors.
    if any(tag in code.lower() for tag in ['<html', '<head', '<body', '<!doctype html']):
        return _apply_structural_fixes(code)
    
    # If it looks like a partial or just content, wrap it!
    # This is the "Safety Net" for weak LLMs
    dna = build_design_dna(user_prompt)
    palette = dna["palette"]
    
    # Simple template wrapper
    template = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SeekSite Proje</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>
        {dna['css']}
        /* Fix for potential invisible content */
        body {{ min-height: 100vh; background: {palette['bg_dark']}; }}
    </style>
</head>
<body>
    {code}
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        // Init animations
        if(typeof AOS !== 'undefined') AOS.init({{ duration: 800, once: true }});
        
        // Navbar effect
        window.addEventListener('scroll', () => {{
            const nav = document.querySelector('nav');
            if(nav) nav.classList.toggle('scrolled', window.scrollY > 50);
        }});
        
        // Mobile toggle scoped
        (function(){{
            const hb = document.querySelector('.hamburger');
            const nl = document.querySelector('.nav-links');
            if(hb && nl) hb.addEventListener('click', () => nl.classList.toggle('active'));
        }})();
    </script>
</body>
</html>"""
    
    return _apply_structural_fixes(template)

def _apply_structural_fixes(code):
    """Fix syntax errors in CSS and common HTML breaks"""
    fixed = code
    
    # Strip ads one more time (safety net)
    fixed = strip_pollinations_ads(fixed)
    
    # Fix common CSS breaks (like box-shadowbox-shadow or incomplete media queries)
    fixed = fixed.replace('box-shadowbox-shadow:', 'box-shadow:')
    
    # Fix unclosed style/script tags
    if fixed.lower().count('<style') > fixed.lower().count('</style>'):
        fixed = fixed + '</style>'
    if fixed.lower().count('<script') > fixed.lower().count('</script>'):
        fixed = fixed + '</script>'
        
    # Ensure </html> exists
    if '</html>' not in fixed.lower():
        fixed = fixed + '</html>'
        
    return fixed

def validate_html(code):
    """Basic validation"""
    if not code.strip():
        return {"valid": False, "issues": ["Empty code"]}
    
    issues = []
    if '<html' not in code.lower(): issues.append("Missing <html>")
    if '</body>' not in code.lower(): issues.append("Missing </body>")
    
    return {
        "valid": len(issues) == 0,
        "issues": issues
    }

def full_fix(code, user_prompt=""):
    """Complete pipeline"""
    cleaned = clean_generated_code(code)
    fixed = auto_fix_html(cleaned, user_prompt)
    validation = validate_html(fixed)
    return fixed, validation


import argparse
import sys
import json
import requests
import re
import os
import time
import uuid
import random
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.live import Live
from prompt_toolkit import PromptSession, prompt as pt_prompt
from prompt_toolkit.styles import Style
from prompt_toolkit.formatted_text import HTML

console = Console()
CLI_VERSION = "v2.1.96"

LOGO_ASCII = """[blue]    ▄▄████▄▄    [/blue]
[blue]  ▄██████████▄  [/blue]
[blue]  ██▄██████▄██  [/blue]
[blue]  ▀██████████▀  [/blue]
[blue]    ▀▀    ▀▀    [/blue]"""

SESSION_DIR = os.path.join(os.getcwd(), '.seeksite', 'sessions')

class SessionManager:
    def __init__(self):
        self.active_session_id = None
        self.messages = []
        self.code = ""
        self.created_at = None

    def create_session(self):
        self.active_session_id = str(uuid.uuid4())[:8]
        self.messages = []
        self.code = ""
        self.created_at = datetime.now().isoformat()
        self.save()

    def list_sessions(self):
        if not os.path.exists(SESSION_DIR): return []
        files = [f for f in os.listdir(SESSION_DIR) if f.endswith('.json')]
        sessions = []
        for f in files:
            try:
                with open(os.path.join(SESSION_DIR, f), 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    sessions.append(data)
            except: pass
        sessions.sort(key=lambda x: x.get('updated_at', ''), reverse=True)
        return sessions

    def load(self, session_id):
        path = os.path.join(SESSION_DIR, f"{session_id}.json")
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.active_session_id = data['id']
                self.messages = data.get('messages', [])
                self.code = data.get('code', '')
                self.created_at = data.get('created_at', datetime.now().isoformat())
            return True
        return False

    def save(self):
        if not self.active_session_id: return
        os.makedirs(SESSION_DIR, exist_ok=True)
        path = os.path.join(SESSION_DIR, f"{self.active_session_id}.json")
        data = {
            "id": self.active_session_id,
            "created_at": self.created_at,
            "updated_at": datetime.now().isoformat(),
            "messages": self.messages,
            "code": self.code
        }
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


def check_trust_folder():
    seeksite_dir = os.path.join(os.getcwd(), '.seeksite')
    console.print()
    panel = Panel(
        Text("Would you like to trust this folder for SeekSite CLI?\nA `.seeksite` directory will be used to save your chat sessions.", justify="center"),
        title="[yellow]❓ Trust Folder?[/yellow]", border_style="yellow", padding=1
    )
    console.print(panel)
    try:
        ans = pt_prompt("Trust workspace? (Y/n) > ").strip().lower()
        if ans not in ['y', 'yes', '']:
            console.print("[red]Workspace not trusted. Exiting.[/red]")
            return False
        os.makedirs(os.path.join(seeksite_dir, 'sessions'), exist_ok=True)
        console.print("[green]✔ Workspace trusted. [/green]\n")
        return True
    except KeyboardInterrupt:
        console.print("")
        return False
    except EOFError:
        console.print("")
        return False

def print_welcome_screen(model, session_manager):
    session_info = f"[cyan]{session_manager.active_session_id}[/cyan]" if session_manager.active_session_id else "[yellow]New[/yellow]"
    
    left_content = Text.from_markup(f"""[bold white]Welcome back![/bold white]\n\n{LOGO_ASCII}\n\n[white]Ollama/{model}[/white] • [white]Design DNA Enhanced[/white]\n[white]{os.getcwd()}[/white]""", justify="center")
    
    right_content = Text.from_markup(f"""[blue]Session Info[/blue]\n[grey85]ID:[/grey85] {session_info}\n[dim italic white]/sessions to view history[/dim italic white]\n\n[blue]What's new[/blue]\n[grey85]Added context-aware conversation sessions.[/grey85]\n[grey85]Workspace local trust and history management.[/grey85]\n[dim italic white]/help for commands[/dim italic white]""")
    
    table = Table.grid(padding=(0, 2))
    table.add_column("left", justify="center", ratio=4)
    table.add_column("divider", justify="center", style="blue")
    table.add_column("right", justify="left", ratio=6)
    
    divider = "│\n│\n│\n│\n│\n│\n│\n│\n│\n│\n│\n│"
    table.add_row(left_content, divider, right_content)
    
    panel = Panel(
        table,
        title=f"[blue] SeekSite CLI {CLI_VERSION} [/blue]",
        title_align="left",
        border_style="blue",
        padding=(1, 2)
    )
    console.print(panel)


def get_installed_models():
    try:
        response = requests.get(OLLAMA_MODELS_URL, timeout=5)
        response.raise_for_status()
        return [m['name'] for m in response.json().get('models', [])]
    except Exception:
        return [DEFAULT_MODEL]

def get_preferences_path():
    return os.path.join(os.getcwd(), '.seeksite', 'prefs.json')

def load_prefs():
    path = get_preferences_path()
    if os.path.exists(path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except: pass
    return {}

def save_pref(key, value):
    prefs = load_prefs()
    prefs[key] = value
    os.makedirs(os.path.dirname(get_preferences_path()), exist_ok=True)
    try:
        with open(get_preferences_path(), 'w', encoding='utf-8') as f:
            json.dump(prefs, f)
    except: pass

def get_initial_model():
    # 1. Check prefs
    prefs = load_prefs()
    if 'last_model' in prefs:
        return prefs['last_model']
    
    # 2. Pick random from Ollama
    models = get_installed_models()
    if models and len(models) > 0:
        # Ignore common technical models if possible, or just pick one
        choice = random.choice(models)
        save_pref('last_model', choice)
        return choice
        
    return "llama3" # fallback if Ollama is empty or unreachable


def single_stream_request(messages, model):
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {
            "temperature": TEMPERATURE,
            "num_predict": 4096
        }
    }
    
    accumulated = ""
    try:
        response = requests.post(
            OLLAMA_API_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            stream=True,
            timeout=STREAM_TIMEOUT
        )
        response.raise_for_status()
        
        for line in response.iter_lines():
            if line:
                line_str = line.decode('utf-8')
                try:
                    data = json.loads(line_str)
                    if 'message' in data:
                        content = data['message'].get('content', '')
                        if content:
                            accumulated += content
                            yield ('chunk', content)
                    if data.get('done'):
                        break
                except json.JSONDecodeError:
                    continue
    except requests.exceptions.RequestException as e:
        yield ('error', str(e))
    
    yield ('done', accumulated)


def generate_website(prompt, model, output_file, session_manager):
    if not session_manager.active_session_id:
        session_manager.create_session()
        
    messages = enhance_prompt(prompt, existing_code=session_manager.code, conversation_history=session_manager.messages)
    dna = build_design_dna(prompt)
    dna_css = dna.get('css', '')
    
    console.print(f"[blue]»[/blue] [white]Model:[/white] [cyan]{model}[/cyan] [white]| Format:[/white] [cyan]{dna.get('category','Enhancement').capitalize()}[/cyan]")
    console.print("[dim]Generating code...[/dim]\n")

    MAX_CONTINUATIONS = 5
    full_accumulated = ""
    current_messages = list(messages)
    
    try:
        for attempt in range(MAX_CONTINUATIONS + 1):
            chunk_accumulated = ""
            is_first_chunk = True
            buffer = ""
            
            for event_type, data in single_stream_request(current_messages, model=model):
                if event_type == 'chunk':
                    if attempt > 0 and is_first_chunk:
                        buffer += data
                        if len(buffer) > 100 or '\n' in buffer or '<' in buffer:
                            chat_patterns = [
                                r'^I\'m sorry.*?\.', r'^Sure.*?\!', r'^\*\*.*?\*\*',
                                r'^Here is the.*?\:', r'^I need the exact snippet.*?\?',
                                r'^Could you please provide.*?\?', r'^Please find the.*?\:',
                                r'^Continuing from where.*?\:',
                            ]
                            cleaned_buffer = buffer
                            for p in chat_patterns:
                                cleaned_buffer = re.sub(p, '', cleaned_buffer, flags=re.IGNORECASE | re.DOTALL).strip()
                            
                            if cleaned_buffer:
                                full_accumulated += cleaned_buffer
                                chunk_accumulated += cleaned_buffer
                                console.print(cleaned_buffer, end="", style="white")
                            is_first_chunk = False
                            buffer = ""
                    else:
                        full_accumulated += data
                        chunk_accumulated += data
                        console.print(data, end="", style="white")
                        
                elif event_type == 'error':
                    console.print(f"\n[red]Error communicating with Ollama: {data}[/red]")
                    return
                    
            stripped = full_accumulated.strip()
            if '</html>' in stripped.lower() or (attempt >= MAX_CONTINUATIONS):
                break
                
            console.print(f"\n[yellow]Model paused. Auto-continuing (step {attempt+1}/{MAX_CONTINUATIONS})...[/yellow]")
            tail = full_accumulated[-200:]
            current_messages.append({"role": "assistant", "content": full_accumulated})
            current_messages.append({
                "role": "user", 
                "content": f"Your code generation was cut off exactly here:\n{tail}\n\nPlease CONTINUE the code starting from the very next character. DO NOT repeat the beginning. DO NOT explain yourself. ONLY write the remaining HTML code."
            })
    except KeyboardInterrupt:
        console.print(f"\n[yellow]Generation interrupted by user.[/yellow]")
        if not full_accumulated.strip():
            return

    console.print(f"\n\n[blue]»[/blue] [white]Applying Design DNA and auto-fixes...[/white]")
    
    cleaned_code = strip_pollinations_ads(full_accumulated)
    if dna_css and "/* ===== BASE DNA ===== */" not in cleaned_code:
        if "</head>" in cleaned_code:
            cleaned_code = cleaned_code.replace("</head>", f"\n<style>\n{dna_css}\n</style>\n</head>")
        elif "<style" not in cleaned_code:
            cleaned_code = f"\n<style>\n{dna_css}\n</style>\n" + cleaned_code

    fixed_code, validation = full_fix(cleaned_code, prompt)
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(fixed_code)
        console.print(f"[green]✔[/green] [white]Saved to [bold]{output_file}[/bold]![/white]")
        
        # Save session
        session_manager.messages.append({"role": "user", "content": prompt})
        session_manager.messages.append({"role": "assistant", "content": "Updated website code based on user requests."})
        if len(session_manager.messages) > 8:
            session_manager.messages = session_manager.messages[-8:]
        session_manager.code = fixed_code
        session_manager.save()
        
    except Exception as e:
        console.print(f"[red]Error saving file: {e}[/red]")


def main():
    parser = argparse.ArgumentParser(description="SeekSite CLI")
    parser.add_argument("-p", "--prompt", type=str, help="Prompt to run")
    parser.add_argument("-m", "--model", type=str, help="Ollama model")
    parser.add_argument("-o", "--output", type=str, default="index.html")
    parser.add_argument("-r", "--resume", type=str, metavar="SESSION_ID", help="Resume a specific session by ID")
    parser.add_argument("-l", "--list", action="store_true", help="List installed Ollama models")
    args = parser.parse_args()
    
    if not check_trust_folder():
        return
    
    session_manager = SessionManager()
    
    if args.resume:
        if session_manager.load(args.resume):
            console.print(f"[green]✔ Resumed session: {args.resume}[/green]")
            # If session has a saved model, we could use it, but user wants "last used ever"
        else:
            console.print(f"[red]Error: Session '{args.resume}' not found.[/red]")
            return
    else:
        # Create a session immediately upon launch
        session_manager.create_session()
            
    # Model Selection Logic
    if args.model:
        model = args.model
        save_pref('last_model', model)
    else:
        model = get_initial_model()
    
    print_welcome_screen(model, session_manager)
    
    if args.list:
        models = get_installed_models()
        console.print(f"\n[blue]Installed Models:[/blue]")
        for m in models:
            console.print(f"  - {m}" + (" [green](Active)[/green]" if m == model else ""))
        return
    
    if args.prompt:
        generate_website(args.prompt, model, args.output, session_manager)
        console.print(f"\n[green]To resume this session later, run:[/green]")
        console.print(f"[bold cyan]python cli.py --resume {session_manager.active_session_id}[/bold cyan]")
        return

    pt_style = Style.from_dict({
        'bottom-toolbar': 'bg:black #aaaaaa',
        'prompt': 'bold #ffffff',
    })

    def bottom_toolbar():
        return HTML(' ? for shortcuts <td width="100%"></td> <style fg="blue">/help</style> <style fg="white">to view commands</style> ')

    session = PromptSession(style=pt_style)
    last_interrupt_time = 0

    while True:
        try:
            console.print("─" * console.width, style="grey50")
            user_input = session.prompt('> ', bottom_toolbar=bottom_toolbar).strip()
            last_interrupt_time = 0
            
            if not user_input:
                continue
                
            if user_input.startswith('/'):
                cmd = user_input.split()[0].lower()
                if cmd in ['/exit', '/quit']:
                    console.print("[blue]Good bye![/blue]")
                    console.print(f"\n[green]To resume this session later, run:[/green]")
                    console.print(f"[bold cyan]python cli.py --resume {session_manager.active_session_id}[/bold cyan]")
                    return
                elif cmd == '/help':
                    console.print("\n[bold]Commands:[/bold]")
                    console.print("  [blue]/help[/blue]           Show this help message")
                    console.print("  [blue]/sessions[/blue]       List your saved chat sessions")
                    console.print("  [blue]/resume <id>[/blue]    Resume a specific chat session")
                    console.print("  [blue]/list[/blue]           List installed Ollama models")
                    console.print("  [blue]/model <name>[/blue]   Set the active model")
                    console.print("  [blue]/exit, /quit[/blue]    Exit the CLI")
                elif cmd == '/sessions':
                    sessions = session_manager.list_sessions()
                    if not sessions:
                        console.print("[yellow]No saved sessions found.[/yellow]")
                    else:
                        console.print("\n[blue]Saved Sessions:[/blue]")
                        for s in sessions:
                            title = s['messages'][-1]['content'][:50] + "..." if s['messages'] else "Empty Chat"
                            title = title.replace('\n', ' ')
                            active = " [green](Active)[/green]" if s['id'] == session_manager.active_session_id else ""
                            console.print(f"  [cyan]{s['id']}[/cyan] : {title}{active}")
                        console.print("\n[white]Type [blue]/resume <id>[/blue] to switch to a session.[/white]")
                elif cmd == '/resume':
                    parts = user_input.split(maxsplit=1)
                    if len(parts) > 1:
                        if session_manager.load(parts[1]):
                            console.print(f"[green]✔ Switched to session {parts[1]}[/green]")
                        else:
                            console.print(f"[red]Error: Session '{parts[1]}' not found.[/red]")
                    else:
                        console.print("[red]Missing session id. Example: /resume 1a2b3c4d[/red]")
                elif cmd == '/list':
                    models = get_installed_models()
                    console.print(f"\n[blue]Installed Models:[/blue]")
                    for m in models:
                        console.print(f"  - {m}" + (" [green](Active)[/green]" if m == model else ""))
                elif cmd == '/model':
                    parts = user_input.split(maxsplit=1)
                    if len(parts) > 1:
                        model = parts[1]
                        save_pref('last_model', model)
                        console.print(f"[green]✔ Model set to {model} (and saved as default)[/green]")
                    else:
                        console.print("[red]Missing model name. Example: /model llama3[/red]")
                else:
                    console.print(f"[yellow]Unknown command. Type /help to see commands.[/yellow]")
            else:
                generate_website(user_input, model, args.output, session_manager)
        except KeyboardInterrupt:
            current_time = time.time()
            if current_time - last_interrupt_time < 2:
                console.print("\n[blue]Good bye![/blue]")
                console.print(f"\n[green]To resume this session later, run:[/green]")
                console.print(f"[bold cyan]python cli.py --resume {session_manager.active_session_id}[/bold cyan]")
                return
            else:
                console.print("\n[yellow]Press Ctrl+C again to exit, or type /exit[/yellow]")
                last_interrupt_time = current_time
            continue
        except EOFError:
            return

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
    finally:
        # End gracefully for windows terminals to restore state
        pass
