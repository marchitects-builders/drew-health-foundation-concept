#!/usr/bin/env python3
"""Generate all Drew Health Foundation pages from shared templates."""
import os
from pathlib import Path

OUT = Path("/home/user/workspace/builds/drew-health")

# ---------- shared bits ----------

NAV_PAGES = [
    ("Programs", "programs.html"),
    ("Our Story", "about.html"),
    ("Community", "community.html"),
    ("Get Involved", "get-involved.html"),
    ("Contact", "contact.html"),
]

LOGO_SVG = '''<svg width="44" height="44" viewBox="0 0 44 44" fill="none" aria-hidden="true">
          <circle cx="22" cy="22" r="21" stroke="currentColor" stroke-width="1.5" opacity="0.15"/>
          <path d="M22 34C22 34 10 26 10 18.5C10 15.5 12.5 13 15.5 13C17.5 13 19.3 14 20.5 15.5L22 17.5L23.5 15.5C24.7 14 26.5 13 28.5 13C31.5 13 34 15.5 34 18.5C34 26 22 34 22 34Z" fill="var(--color-primary)" opacity="0.9"/>
          <path d="M26 14C27 12 28.5 10 31 10C31 10 30 15 27 18C24 21 22 22 22 22" stroke="var(--color-accent)" stroke-width="1.8" stroke-linecap="round" fill="none"/>
          <path d="M28 16C29 14.5 30 13 30 13" stroke="var(--color-accent)" stroke-width="1.2" stroke-linecap="round" fill="none" opacity="0.6"/>
        </svg>'''

LOGO_SVG_SM = '''<svg width="36" height="36" viewBox="0 0 44 44" fill="none" aria-hidden="true">
              <circle cx="22" cy="22" r="21" stroke="currentColor" stroke-width="1.5" opacity="0.15"/>
              <path d="M22 34C22 34 10 26 10 18.5C10 15.5 12.5 13 15.5 13C17.5 13 19.3 14 20.5 15.5L22 17.5L23.5 15.5C24.7 14 26.5 13 28.5 13C31.5 13 34 15.5 34 18.5C34 26 22 34 22 34Z" fill="var(--color-primary)" opacity="0.9"/>
              <path d="M26 14C27 12 28.5 10 31 10C31 10 30 15 27 18C24 21 22 22 22 22" stroke="var(--color-accent)" stroke-width="1.8" stroke-linecap="round" fill="none"/>
            </svg>'''


def header(active_page: str) -> str:
    """Active page can be one of: programs, about, community, involved, contact, home, or program-sub (which highlights Programs)."""
    desktop_links = []
    for label, href in NAV_PAGES:
        is_active = (
            (active_page == "programs" and href == "programs.html") or
            (active_page == "about" and href == "about.html") or
            (active_page == "community" and href == "community.html") or
            (active_page == "involved" and href == "get-involved.html") or
            (active_page == "contact" and href == "contact.html") or
            (active_page == "program-sub" and href == "programs.html")
        )
        cls = ' class="active" aria-current="page"' if is_active else ""
        desktop_links.append(f'        <a href="{href}"{cls}>{label}</a>')
    desktop_nav = "\n".join(desktop_links)

    mobile_links = []
    for label, href in NAV_PAGES:
        mobile_links.append(f'      <a href="{href}">{label}</a>')
    mobile_nav = "\n".join(mobile_links)

    home_class = " active" if active_page == "home" else ""

    return f'''  <a href="#main" class="skip-link">Skip to content</a>

  <header class="site-header" role="banner">
    <div class="header-inner">
      <a href="index.html" class="logo-link{home_class}" aria-label="Drew Health Foundation home">
        {LOGO_SVG}
        <div class="logo-text">
          Drew Health
          <span>Foundation</span>
        </div>
      </a>

      <nav class="nav-desktop" aria-label="Primary navigation">
{desktop_nav}
      </nav>

      <div class="header-actions">
        <button class="theme-toggle" data-theme-toggle aria-label="Switch to dark mode">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        </button>
        <a href="get-involved.html" class="btn btn-primary btn-donate-desktop" style="display:none;">Donate</a>
        <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
        </button>
      </div>
    </div>

    <nav id="mobile-nav" class="mobile-nav" aria-label="Mobile navigation">
{mobile_nav}
      <a href="get-involved.html" class="btn btn-primary btn-lg">Donate</a>
    </nav>
  </header>'''


FOOTER = f'''  <footer class="site-footer" role="contentinfo">
    <div class="footer-inner">
      <div class="footer-top">
        <div class="footer-brand">
          <a href="index.html" class="logo-link" aria-label="Drew Health Foundation home">
            {LOGO_SVG_SM}
            <div class="logo-text">
              Drew Health
              <span>Foundation</span>
            </div>
          </a>
          <p>Serving East Palo Alto and East Menlo Park with health awareness, affordable housing, educational support, and youth enrichment since 1967.</p>
        </div>
        <div class="footer-col">
          <h4>Programs</h4>
          <ul role="list">
            <li><a href="health-awareness.html">Health Awareness</a></li>
            <li><a href="affordable-housing.html">Affordable Housing</a></li>
            <li><a href="youth-enrichment.html">Youth Enrichment</a></li>
            <li><a href="scholarships.html">Scholarships</a></li>
            <li><a href="senior-support.html">Senior Support</a></li>
            <li><a href="community-grants.html">Community Grants</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Foundation</h4>
          <ul role="list">
            <li><a href="about.html">Our Story</a></li>
            <li><a href="community.html">Community Partners</a></li>
            <li><a href="get-involved.html">Donate</a></li>
            <li><a href="get-involved.html">Volunteer</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <div class="footer-legal">
          <p>&copy; 2025 Drew Health Foundation. All rights reserved. A 501(c)(3) nonprofit organization. EIN: 94 1647797. All donations are tax deductible to the extent allowed by law.</p>
          <p>Drew Health Foundation does not discriminate on the basis of race, color, national origin, sex, age, or disability in its programs, activities, or employment practices.</p>
          <p>ADA Accessible. Health information provided by Drew Health Foundation is for educational purposes only and does not constitute medical advice. Please consult a qualified healthcare provider for medical guidance. We are committed to protecting your privacy in accordance with applicable laws.</p>
        </div>
        <div class="footer-links">
          <a href="#">Privacy</a>
          <a href="#">Terms</a>
          <a href="#">Accessibility</a>
        </div>
      </div>
    </div>
  </footer>'''


SCHEMA_JSONLD = '''  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": ["NGO", "MedicalOrganization"],
    "name": "Drew Health Foundation",
    "alternateName": "DHF",
    "url": "https://drewhealthfoundation.org",
    "description": "To provide our East Palo Alto and East Menlo Park community with health awareness, affordable housing, educational support, youth enrichment and grant awarding through our community involvement and financial resources.",
    "foundingDate": "1967",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "PO Box 50997",
      "addressLocality": "East Palo Alto",
      "addressRegion": "CA",
      "postalCode": "94303",
      "addressCountry": "US"
    },
    "telephone": "+1-650-328-1619",
    "nonprofitStatus": "Nonprofit501c3",
    "taxID": "94 1647797",
    "areaServed": [
      {"@type": "City", "name": "East Palo Alto"},
      {"@type": "City", "name": "East Menlo Park"}
    ],
    "knowsAbout": ["Health Awareness", "Affordable Housing", "Youth Enrichment", "Scholarships", "Senior Support", "Community Grants"]
  }
  </script>'''


SCRIPTS = '''  <script src="./main.js" defer></script>'''


def page(title: str, description: str, active: str, body: str) -> str:
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300..900&family=Inter:wght@300..700&display=swap" rel="stylesheet">

  <script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js" defer></script>

  <link rel="stylesheet" href="./base.css">
  <link rel="stylesheet" href="./style.css">

{SCHEMA_JSONLD}
</head>
<body>
{header(active)}

  <main id="main">
{body}
  </main>

{FOOTER}

{SCRIPTS}
</body>
</html>
'''


# ---------- shared section helpers ----------

def page_hero(eyebrow: str, title: str, subtitle: str, image: str = None, alt: str = None, variant: str = "compact") -> str:
    """variant: 'full' (homepage hero with image bg) or 'compact' (page hero with side image)"""
    if variant == "full":
        return f'''    <section class="hero" aria-labelledby="hero-heading">
      <div class="hero-bg">
        <img src="./assets/{image}" alt="{alt}" width="1456" height="816" loading="eager" decoding="async">
        <div class="hero-overlay"></div>
      </div>
      <div class="hero-content">
        <div class="hero-badge">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
          {eyebrow}
        </div>
        <h1 id="hero-heading">{title}</h1>
        <p>{subtitle}</p>
        <div class="hero-ctas">
          <a href="get-involved.html" class="btn btn-primary btn-lg">Support Our Mission</a>
          <a href="programs.html" class="btn btn-outline btn-lg">Explore Programs</a>
        </div>
      </div>
    </section>'''
    else:
        return f'''    <section class="page-hero" aria-labelledby="page-hero-heading">
      <div class="page-hero-inner">
        <span class="section-label">{eyebrow}</span>
        <h1 id="page-hero-heading">{title}</h1>
        <p>{subtitle}</p>
      </div>
    </section>'''


def breadcrumbs(items):
    """items: list of (label, href|None). Last item has href=None and is current."""
    parts = ['    <nav class="breadcrumbs" aria-label="Breadcrumb"><ol>']
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'      <li><a href="{href}">{label}</a></li>')
        else:
            parts.append(f'      <li aria-current="page">{label}</li>')
    parts.append("    </ol></nav>")
    return "\n".join(parts)


# ---------- BUILD PAGES ----------

# ===== INDEX (HOME) =====
home_body = f'''{page_hero(
    "Nearly 60 Years of Service",
    "Caring for East Palo Alto Since 1967",
    "Providing health awareness, affordable housing, educational support, and youth enrichment to our community through decades of dedication and partnership.",
    image="hero.png",
    alt="Diverse community members gathering at the East Palo Alto health fair, smiling together",
    variant="full"
)}

    <!-- PROGRAMS PREVIEW -->
    <section class="section" aria-labelledby="programs-preview-heading">
      <div class="section-inner">
        <div class="section-header fade-in">
          <span class="section-label">What We Do</span>
          <h2 id="programs-preview-heading" class="section-title">Six Ways We Serve</h2>
          <p class="section-desc">For nearly six decades, Drew Health Foundation has served East Palo Alto and East Menlo Park through programs that uplift every generation.</p>
        </div>
        <div class="programs-grid">
          <a href="health-awareness.html" class="program-card program-card-link fade-in">
            <div class="program-card-img"><img src="./assets/health-awareness.png" alt="Nurse providing a blood pressure screening to a community member at a health fair" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="heart-pulse" class="program-icon"></i>
              <h3>Health Awareness</h3>
              <p>Free health screenings, preventive care education, and community health information sessions.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="affordable-housing.html" class="program-card program-card-link fade-in">
            <div class="program-card-img"><img src="./assets/affordable-housing.png" alt="Well maintained affordable housing complex with green landscaping" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="home" class="program-icon"></i>
              <h3>Affordable Housing</h3>
              <p>Section 8 housing assistance for women in need, providing safe and stable homes.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="youth-enrichment.html" class="program-card program-card-link fade-in">
            <div class="program-card-img"><img src="./assets/youth-enrichment.png" alt="Teenagers participating in community youth program activities" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="users" class="program-icon"></i>
              <h3>Youth Enrichment</h3>
              <p>Mentorship, educational workshops, and activities that empower young people to reach their potential.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="scholarships.html" class="program-card program-card-link fade-in">
            <div class="program-card-img"><img src="./assets/scholarships.png" alt="Young woman in graduation cap and gown holding a scholarship certificate" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="graduation-cap" class="program-icon"></i>
              <h3>Scholarships</h3>
              <p>Financial support for local students pursuing higher education and community leadership.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="senior-support.html" class="program-card program-card-link fade-in">
            <div class="program-card-img"><img src="./assets/senior-support.png" alt="Seniors socializing and playing cards at a community center" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="hand-heart" class="program-icon"></i>
              <h3>Senior Support</h3>
              <p>Partnerships with senior centers to provide companionship, resources, and enrichment.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="community-grants.html" class="program-card program-card-link fade-in">
            <div class="program-card-img"><img src="./assets/community-grants.png" alt="Community members celebrating at a grant presentation ceremony" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="badge-dollar-sign" class="program-icon"></i>
              <h3>Community Grants</h3>
              <p>Financial grants to local organizations and initiatives that strengthen our community.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
        </div>
        <div class="section-cta fade-in">
          <a href="programs.html" class="btn btn-outline btn-lg">View All Programs</a>
        </div>
      </div>
    </section>

    <!-- OUR STORY TEASER -->
    <section class="section section-forest" aria-labelledby="story-teaser-heading">
      <div class="section-inner">
        <div class="story-grid">
          <div class="story-content fade-in">
            <span class="section-label">Our Story</span>
            <h2 id="story-teaser-heading" class="section-title">A Legacy Rooted in Care</h2>
            <p>The Drew Health Foundation was born from the community's response to the closure of the Charles Drew Health Clinic, where medical and dental services had been a lifeline for East Palo Alto residents.</p>
            <p>Founded in 1967, the Foundation has evolved across decades to meet changing community needs, while staying true to its mission of caring for our community's health, housing, and future.</p>
            <div class="story-cta-row">
              <a href="about.html" class="btn btn-accent btn-lg">Read Our Full Story</a>
            </div>
          </div>
          <div class="story-image fade-in">
            <img src="./assets/health-awareness.png" alt="Community health screening at a local fair" width="600" height="450" loading="lazy" decoding="async">
          </div>
        </div>
      </div>
    </section>

    <!-- IMPACT STATS -->
    <section class="section section-stats" aria-label="Community impact statistics">
      <div class="section-inner">
        <div class="section-header fade-in" style="text-align:center;">
          <span class="section-label">Our Impact</span>
          <h2 class="section-title" style="margin-inline:auto;">By the Numbers</h2>
        </div>
        <div class="stats-grid fade-in">
          <div class="stat-item"><div class="stat-number" data-count="57">0</div><div class="stat-label">Years of Service</div></div>
          <div class="stat-item"><div class="stat-number" data-count="10" data-suffix="+">0</div><div class="stat-label">Community Partners</div></div>
          <div class="stat-item"><div class="stat-number" data-count="6">0</div><div class="stat-label">Core Programs</div></div>
          <div class="stat-item"><div class="stat-number" data-count="2" data-suffix=" Cities">0</div><div class="stat-label">Communities Served</div></div>
        </div>
      </div>
    </section>

    <!-- DONATE CTA -->
    <section class="section section-donate-cta" aria-labelledby="donate-cta-heading">
      <div class="section-inner">
        <div class="donate-cta-card fade-in">
          <span class="section-label">Make a Difference</span>
          <h2 id="donate-cta-heading" class="section-title">Your Gift Changes Lives</h2>
          <p>Every dollar supports health screenings, scholarships for local students, housing assistance, and the programs that keep our community strong. Tax deductible contributions go directly to the work.</p>
          <div class="cta-row">
            <a href="get-involved.html" class="btn btn-primary btn-lg">Donate Today</a>
            <a href="get-involved.html" class="btn btn-outline btn-lg">Volunteer With Us</a>
          </div>
        </div>
      </div>
    </section>

    <!-- CONTACT TEASER -->
    <section class="section section-contact-teaser" aria-labelledby="contact-teaser-heading">
      <div class="section-inner">
        <div class="contact-teaser-grid fade-in">
          <div>
            <span class="section-label">Reach Out</span>
            <h2 id="contact-teaser-heading" class="section-title">We Would Love to Hear From You</h2>
            <p>Questions about our programs, want to get involved, or need community resources? Send us a note.</p>
          </div>
          <div class="contact-teaser-info">
            <div class="contact-detail"><i data-lucide="map-pin" class="contact-detail-icon"></i><p>PO Box 50997<br>East Palo Alto, CA 94303</p></div>
            <div class="contact-detail"><i data-lucide="phone" class="contact-detail-icon"></i><p><a href="tel:+16503281619">(650) 328 1619</a></p></div>
            <a href="contact.html" class="btn btn-primary">Contact Us</a>
          </div>
        </div>
      </div>
    </section>'''

(OUT / "index.html").write_text(page(
    "Drew Health Foundation | Caring for East Palo Alto Since 1967",
    "Drew Health Foundation provides health awareness, affordable housing, educational support, youth enrichment and community grants to East Palo Alto and East Menlo Park since 1967.",
    "home",
    home_body
))


# ===== ABOUT (OUR STORY) =====
about_body = f'''{page_hero(
    "Our Story",
    "A Legacy Rooted in Care",
    "From the closure of the Charles Drew Health Clinic to nearly six decades of service, our story is the story of East Palo Alto.",
    variant="compact"
)}

    <section class="section">
      <div class="section-inner narrow">
        <div class="prose fade-in">
          <h2>Born From a Community Response</h2>
          <p>The Drew Health Foundation was born from the community's response to the closure of the Charles Drew Health Clinic, where medical and dental services had been a lifeline for East Palo Alto residents. When the clinic closed its doors, neighbors, faith leaders, and local advocates refused to let that lifeline disappear.</p>
          <p>What began as an act of community preservation became a Foundation that has now served East Palo Alto and East Menlo Park for nearly sixty years.</p>

          <figure class="prose-figure">
            <img src="./assets/health-awareness.png" alt="Community health screening at a local fair" width="1200" height="675" loading="lazy" decoding="async">
            <figcaption>Health screenings have been at the heart of our work since 1967.</figcaption>
          </figure>

          <h2>1967: Founding</h2>
          <p>Founded in 1967, the Foundation originally focused on continuing the clinic's mission of providing medical care, dental services, and health screenings to underserved families. Volunteer physicians, dentists, and community health workers stepped in where institutional care had stepped out.</p>
          <p>For families in East Palo Alto, the Foundation meant access to a doctor, a dentist, a screening, a referral. It meant being seen.</p>

          <h2>The 1990s: A New Direction</h2>
          <p>In the 1990s, the Foundation evolved to meet changing community needs. As the local healthcare landscape shifted and new clinics opened, the Foundation refocused its work toward health screenings, preventive care, community health education, and a strong emphasis on supporting young people.</p>
          <p>This was the era when our scholarship program took shape, when our partnerships with local senior centers deepened, and when we began awarding community grants to neighborhood organizations doing essential work.</p>

          <h2>Today</h2>
          <p>Today, with nearly 60 years of service, Drew Health Foundation continues to grow while staying true to its roots. We run six core programs spanning health, housing, education, youth, seniors, and community grants. We partner with ten local organizations that strengthen the fabric of East Palo Alto.</p>
          <p>The clinic that gave us our name is gone. The mission it served is not.</p>
        </div>

        <div class="story-timeline-block fade-in">
          <h3>Our Timeline</h3>
          <div class="story-timeline story-timeline-vertical">
            <div class="timeline-item"><span class="timeline-year">1967</span><span class="timeline-desc">Founded after the closure of Charles Drew Health Clinic. Volunteer doctors and dentists carry forward the mission of community care.</span></div>
            <div class="timeline-item"><span class="timeline-year">1990s</span><span class="timeline-desc">Refocused on preventive care, health education, scholarships, and youth support as the local clinical landscape evolved.</span></div>
            <div class="timeline-item"><span class="timeline-year">2000s</span><span class="timeline-desc">Affordable housing program expands, providing Section 8 assistance for women in need.</span></div>
            <div class="timeline-item"><span class="timeline-year">Today</span><span class="timeline-desc">Six core programs serving health, housing, education, youth, seniors, and community grants across East Palo Alto and East Menlo Park.</span></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-forest" aria-labelledby="mission-heading">
      <div class="section-inner narrow">
        <div class="fade-in" style="text-align:center;">
          <span class="section-label">Mission</span>
          <h2 id="mission-heading" class="section-title" style="margin-inline:auto;">Our Mission</h2>
          <p class="lede" style="margin-inline:auto;">To provide our East Palo Alto and East Menlo Park community with health awareness, affordable housing, educational support, youth enrichment, and grant awarding through our community involvement and financial resources.</p>
          <div class="cta-row" style="justify-content:center; margin-top:var(--space-8);">
            <a href="get-involved.html" class="btn btn-accent btn-lg">Support Our Mission</a>
            <a href="programs.html" class="btn btn-outline btn-lg">Explore Our Programs</a>
          </div>
        </div>
      </div>
    </section>'''

(OUT / "about.html").write_text(page(
    "Our Story | Drew Health Foundation",
    "From the closure of the Charles Drew Health Clinic in 1967 to nearly six decades of community service, the story of Drew Health Foundation is the story of East Palo Alto.",
    "about",
    about_body
))


# ===== PROGRAMS OVERVIEW =====
programs_body = f'''{page_hero(
    "Programs",
    "Six Programs, One Community",
    "For nearly six decades, Drew Health Foundation has served East Palo Alto and East Menlo Park through programs that uplift every generation.",
    variant="compact"
)}

    <section class="section">
      <div class="section-inner">
        <div class="programs-grid fade-in">
          <a href="health-awareness.html" class="program-card program-card-link">
            <div class="program-card-img"><img src="./assets/health-awareness.png" alt="Nurse providing a blood pressure screening to a community member at a health fair" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="heart-pulse" class="program-icon"></i>
              <h3>Health Awareness</h3>
              <p>Free health screenings, preventive care education, and community health information sessions throughout the year.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="affordable-housing.html" class="program-card program-card-link">
            <div class="program-card-img"><img src="./assets/affordable-housing.png" alt="Well maintained affordable housing complex with green landscaping" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="home" class="program-icon"></i>
              <h3>Affordable Housing</h3>
              <p>Section 8 housing assistance for women in need, continuing a long tradition of safe and stable homes.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="youth-enrichment.html" class="program-card program-card-link">
            <div class="program-card-img"><img src="./assets/youth-enrichment.png" alt="Teenagers participating in community youth program activities" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="users" class="program-icon"></i>
              <h3>Youth Enrichment</h3>
              <p>Mentorship programs, educational workshops, and activities that empower young people.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="scholarships.html" class="program-card program-card-link">
            <div class="program-card-img"><img src="./assets/scholarships.png" alt="Young woman in graduation cap and gown holding a scholarship certificate" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="graduation-cap" class="program-icon"></i>
              <h3>Scholarships</h3>
              <p>Financial support for local students pursuing higher education, investing in the next generation.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="senior-support.html" class="program-card program-card-link">
            <div class="program-card-img"><img src="./assets/senior-support.png" alt="Seniors socializing and playing cards at a community center" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="hand-heart" class="program-icon"></i>
              <h3>Senior Support</h3>
              <p>Partnerships with senior centers for companionship, resources, and enrichment for elders.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
          <a href="community-grants.html" class="program-card program-card-link">
            <div class="program-card-img"><img src="./assets/community-grants.png" alt="Community members celebrating at a grant presentation ceremony" width="600" height="400" loading="lazy" decoding="async"></div>
            <div class="program-card-body">
              <i data-lucide="badge-dollar-sign" class="program-icon"></i>
              <h3>Community Grants</h3>
              <p>Financial grants to local organizations and initiatives that strengthen our community fabric.</p>
              <span class="card-link-cta">Learn more <i data-lucide="arrow-right"></i></span>
            </div>
          </a>
        </div>
      </div>
    </section>

    <section class="section section-forest">
      <div class="section-inner narrow" style="text-align:center;">
        <div class="fade-in">
          <span class="section-label">Get Involved</span>
          <h2 class="section-title" style="margin-inline:auto;">Help Us Keep These Programs Running</h2>
          <p class="lede" style="margin-inline:auto;">Every program on this page exists because of community support. Donations, volunteer hours, and partnerships keep them alive.</p>
          <div class="cta-row" style="justify-content:center; margin-top:var(--space-6);">
            <a href="get-involved.html" class="btn btn-accent btn-lg">Support Our Work</a>
          </div>
        </div>
      </div>
    </section>'''

(OUT / "programs.html").write_text(page(
    "Programs | Drew Health Foundation",
    "Six core programs serving East Palo Alto and East Menlo Park: health awareness, affordable housing, youth enrichment, scholarships, senior support, and community grants.",
    "programs",
    programs_body
))


# ===== PROGRAM DETAIL PAGES =====

def program_detail(slug, title, eyebrow, hero_subtitle, image, alt, icon, intro_paras, what_we_do_items, who_serves, related):
    """Generate a program detail page."""
    intro_html = "\n".join(f"          <p>{p}</p>" for p in intro_paras)
    what_we_do_html = "\n".join(
        f'''            <li><i data-lucide="check-circle"></i><div><strong>{title_}</strong><span>{desc}</span></div></li>'''
        for title_, desc in what_we_do_items
    )
    related_html = "\n".join(
        f'''          <a href="{href}" class="related-card"><i data-lucide="{ic}"></i><span>{label}</span></a>'''
        for label, href, ic in related
    )

    body = f'''    <section class="page-hero page-hero-program">
      <div class="page-hero-inner">
        {breadcrumbs([("Home", "index.html"), ("Programs", "programs.html"), (title, None)])}
        <div class="program-hero-row">
          <div class="program-hero-text">
            <span class="section-label">{eyebrow}</span>
            <h1>{title}</h1>
            <p>{hero_subtitle}</p>
            <div class="cta-row">
              <a href="get-involved.html" class="btn btn-primary btn-lg">Support This Program</a>
              <a href="contact.html" class="btn btn-outline btn-lg">Get In Touch</a>
            </div>
          </div>
          <div class="program-hero-image">
            <img src="./assets/{image}" alt="{alt}" width="800" height="600" loading="eager" decoding="async">
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-inner narrow">
        <div class="prose fade-in">
          <i data-lucide="{icon}" class="prose-icon"></i>
{intro_html}
        </div>
      </div>
    </section>

    <section class="section section-surface-2">
      <div class="section-inner narrow">
        <div class="fade-in">
          <span class="section-label">What We Do</span>
          <h2 class="section-title">In Practice</h2>
        </div>
        <ul class="check-list fade-in">
{what_we_do_html}
        </ul>
      </div>
    </section>

    <section class="section section-forest">
      <div class="section-inner narrow">
        <div class="fade-in">
          <span class="section-label">Who We Serve</span>
          <h2 class="section-title">Community First</h2>
          <p class="lede">{who_serves}</p>
          <div class="cta-row" style="margin-top:var(--space-8);">
            <a href="get-involved.html" class="btn btn-accent btn-lg">Help Fund This Work</a>
            <a href="programs.html" class="btn btn-outline btn-lg">All Programs</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-inner">
        <div class="fade-in">
          <span class="section-label">Explore More</span>
          <h2 class="section-title">Other Programs</h2>
        </div>
        <div class="related-grid fade-in">
{related_html}
        </div>
      </div>
    </section>'''

    return body


PROGRAMS = {
    "health-awareness": {
        "title": "Health Awareness",
        "eyebrow": "Program",
        "hero_subtitle": "Free health screenings, preventive care education, and community health information so families can take charge of their wellbeing.",
        "image": "health-awareness.png",
        "alt": "Nurse providing a blood pressure screening to a community member at a health fair",
        "icon": "heart-pulse",
        "intro": [
            "Health awareness has been at the heart of Drew Health Foundation since 1967. When the Charles Drew Health Clinic closed, the Foundation was born to make sure that families in East Palo Alto could still get a screening, ask a clinician a question, and learn how to take care of themselves and their loved ones.",
            "Today our health awareness work focuses on prevention. Most of what threatens community health, hypertension, diabetes, heart disease, can be caught early and managed when people have access to information, screenings, and trusted partners. We bring those resources directly to the community.",
            "We organize community health fairs, host preventive care education sessions, partner with nurses and physicians for free screenings, and distribute clear, plain language health information across East Palo Alto and East Menlo Park.",
        ],
        "what_we_do": [
            ("Free Community Screenings", "Blood pressure, blood sugar, BMI, and basic vitals at community events throughout the year."),
            ("Preventive Care Education", "Workshops on heart health, diabetes prevention, nutrition, and active living, in partnership with local clinicians."),
            ("Health Information Sessions", "Plain language guides and Q&A events on managing chronic conditions and navigating local healthcare."),
            ("Annual Health Fair", "Our flagship gathering connects neighbors with screenings, providers, and resources in one place."),
        ],
        "who_serves": "Families in East Palo Alto and East Menlo Park, especially those without consistent access to primary care. No appointment, no insurance, no questions asked.",
        "related": [
            ("Affordable Housing", "affordable-housing.html", "home"),
            ("Senior Support", "senior-support.html", "hand-heart"),
            ("Community Grants", "community-grants.html", "badge-dollar-sign"),
        ],
    },
    "affordable-housing": {
        "title": "Affordable Housing",
        "eyebrow": "Program",
        "hero_subtitle": "Section 8 housing assistance for women in need, continuing a long tradition of providing safe, stable homes in our community.",
        "image": "affordable-housing.png",
        "alt": "Well maintained affordable housing complex with green landscaping",
        "icon": "home",
        "intro": [
            "Stable housing is the foundation everything else is built on. Health follows housing. Education follows housing. A child's future follows housing. That is why affordable housing has been a part of Drew Health Foundation's work for decades.",
            "Our affordable housing program focuses on Section 8 housing assistance for women in need, including single mothers, women escaping unsafe situations, elders on fixed incomes, and women rebuilding after hardship. We work alongside the federal Housing Choice Voucher program and local partners to help residents find and keep safe, stable homes.",
            "This work continues a long tradition in our community of refusing to let neighbors fall through the cracks. A Section 8 voucher is more than a subsidy. It is a key to a door that stays locked behind a family at night.",
        ],
        "what_we_do": [
            ("Section 8 Voucher Support", "Guidance for women applying to and maintaining Housing Choice Vouchers in San Mateo County."),
            ("Housing Stability Resources", "Connections to legal aid, tenant rights education, and case management when housing is at risk."),
            ("Safe and Stable Placements", "Partnerships with vetted local landlords and housing providers committed to fair, dignified treatment."),
            ("Long Term Advocacy", "Ongoing advocacy for affordable housing supply and tenant protections in East Palo Alto."),
        ],
        "who_serves": "Women and women led households in East Palo Alto and East Menlo Park who need support securing or maintaining safe, affordable housing.",
        "related": [
            ("Health Awareness", "health-awareness.html", "heart-pulse"),
            ("Senior Support", "senior-support.html", "hand-heart"),
            ("Community Grants", "community-grants.html", "badge-dollar-sign"),
        ],
    },
    "youth-enrichment": {
        "title": "Youth Enrichment",
        "eyebrow": "Program",
        "hero_subtitle": "Mentorship, educational workshops, and activities that empower young people in East Palo Alto to reach their full potential.",
        "image": "youth-enrichment.png",
        "alt": "Teenagers participating in community youth program activities",
        "icon": "users",
        "intro": [
            "Every young person in East Palo Alto deserves a path to their own definition of a good life. Our youth enrichment work exists to clear that path of unnecessary obstacles and to surround young people with the mentors, opportunities, and encouragement they need.",
            "We support local youth through mentorship pairings, educational workshops, leadership programs, and partnerships with proven local youth organizations like the Children's Day Committee, the EPA Greyhounds, the EPA Boxing Club, and Ravenswood Little League.",
            "Our approach is simple. Meet young people where they are. Honor what they bring. Open doors and walk alongside them while they decide which to step through.",
        ],
        "what_we_do": [
            ("Mentorship Programs", "Pairings with caring adults from the community for one on one guidance and consistent support."),
            ("Educational Workshops", "After school and summer workshops on study skills, financial literacy, college planning, and career exploration."),
            ("Activity Partnerships", "Funding and support for local sports leagues, arts programs, and youth groups."),
            ("Leadership Development", "Opportunities for young people to lead community service projects and develop their voice."),
        ],
        "who_serves": "Young people aged 8 through 18 in East Palo Alto and East Menlo Park, with priority for first generation college students and youth from under resourced families.",
        "related": [
            ("Scholarships", "scholarships.html", "graduation-cap"),
            ("Community Grants", "community-grants.html", "badge-dollar-sign"),
            ("Health Awareness", "health-awareness.html", "heart-pulse"),
        ],
    },
    "scholarships": {
        "title": "Scholarships",
        "eyebrow": "Program",
        "hero_subtitle": "Financial support for local students pursuing higher education, investing directly in the next generation of community leaders.",
        "image": "scholarships.png",
        "alt": "Young woman in graduation cap and gown holding a scholarship certificate",
        "icon": "graduation-cap",
        "intro": [
            "A college acceptance letter should not feel like a financial trap. For too many East Palo Alto students, the cost of higher education has been the obstacle that decided their future for them. Our scholarship program exists so that does not happen.",
            "Each year, Drew Health Foundation awards scholarships to local students pursuing two year degrees, four year degrees, and trade certifications. Our awards help cover tuition, books, fees, transportation, and the everyday costs that surround going to school.",
            "We invest in students because students invest back. Many of our scholarship recipients have returned to East Palo Alto as nurses, teachers, social workers, mechanics, and business owners. The community that raised them is the community they raise.",
        ],
        "what_we_do": [
            ("Annual Scholarship Awards", "Direct financial awards to graduating high school seniors and continuing college students from East Palo Alto and East Menlo Park."),
            ("Trade and Certification Support", "Funding for vocational training and certification programs, not just four year degrees."),
            ("Mentorship Pairings", "Recipients are matched with community mentors who have walked similar paths."),
            ("Transparent Selection", "A community panel reviews applications based on need, intent, and ties to the community."),
        ],
        "who_serves": "Graduating high school seniors and continuing college students with strong ties to East Palo Alto or East Menlo Park, with priority for first generation students.",
        "related": [
            ("Youth Enrichment", "youth-enrichment.html", "users"),
            ("Community Grants", "community-grants.html", "badge-dollar-sign"),
            ("Get Involved", "get-involved.html", "heart"),
        ],
    },
    "senior-support": {
        "title": "Senior Support",
        "eyebrow": "Program",
        "hero_subtitle": "Partnerships with local senior centers to provide companionship, resources, and enrichment for our elderly community members.",
        "image": "senior-support.png",
        "alt": "Seniors socializing and playing cards at a community center",
        "icon": "hand-heart",
        "intro": [
            "Our elders raised this community. Senior support is how we return the care. We work in close partnership with the EPA Senior Center and other community based organizations to make sure that elders in East Palo Alto and East Menlo Park stay connected, supported, and seen.",
            "Isolation is one of the most serious health risks our elders face. Our senior support work focuses on the things that fight isolation directly, regular gatherings, shared meals, transportation help, health screenings on site, and intergenerational programs that bring young people and elders into the same room.",
            "We also help elders navigate the systems that can be hard to manage alone, Medicare, Social Security, in home support services, and local resources for housing, food, and health.",
        ],
        "what_we_do": [
            ("Senior Center Partnerships", "Direct support for programming at the EPA Senior Center and partner sites."),
            ("Companionship Programs", "Volunteer visits and check ins for elders living alone or with limited support."),
            ("On Site Health Screenings", "Bringing blood pressure and basic health checks directly to senior gatherings."),
            ("Resource Navigation", "Help with Medicare, Social Security, in home services, and local benefits."),
        ],
        "who_serves": "Adults 60 and older in East Palo Alto and East Menlo Park, with attention to elders living alone, on fixed incomes, or with limited family support.",
        "related": [
            ("Health Awareness", "health-awareness.html", "heart-pulse"),
            ("Affordable Housing", "affordable-housing.html", "home"),
            ("Community Grants", "community-grants.html", "badge-dollar-sign"),
        ],
    },
    "community-grants": {
        "title": "Community Grants",
        "eyebrow": "Program",
        "hero_subtitle": "Financial grants to local organizations and initiatives that strengthen the fabric of our community.",
        "image": "community-grants.png",
        "alt": "Community members celebrating at a grant presentation ceremony",
        "icon": "badge-dollar-sign",
        "intro": [
            "We do not have to do this work alone. East Palo Alto is home to dozens of small organizations doing essential work, feeding neighbors, coaching kids, running a library program, hosting a youth boxing gym. Most of them are stretched thin and rarely make it onto the radar of larger funders.",
            "Our community grants program exists to back those organizations directly. We make small to mid sized grants to local groups whose work strengthens the fabric of East Palo Alto and East Menlo Park. We trust local leaders with the money because they are the experts on their own communities.",
            "Every year, our grants flow to programs ranging from food assistance and youth sports leagues to library partnerships and senior gatherings. The list of partners on our community page is the visible result of decades of this work.",
        ],
        "what_we_do": [
            ("Direct Grants to Local Groups", "Unrestricted and program restricted grants to small and mid sized community organizations."),
            ("Trust Based Funding", "Simple applications, light reporting, and trust in local leaders to do the work."),
            ("Community Driven Selection", "Funding decisions reviewed by people from East Palo Alto, not outsiders."),
            ("Capacity Building", "Connections to volunteer support, board governance help, and other foundations when useful."),
        ],
        "who_serves": "Nonprofit and community organizations that primarily serve residents of East Palo Alto and East Menlo Park.",
        "related": [
            ("Health Awareness", "health-awareness.html", "heart-pulse"),
            ("Youth Enrichment", "youth-enrichment.html", "users"),
            ("Community Partners", "community.html", "globe"),
        ],
    },
}

for slug, info in PROGRAMS.items():
    body = program_detail(
        slug,
        info["title"],
        info["eyebrow"],
        info["hero_subtitle"],
        info["image"],
        info["alt"],
        info["icon"],
        info["intro"],
        info["what_we_do"],
        info["who_serves"],
        info["related"],
    )
    title_full = f'{info["title"]} | Drew Health Foundation'
    desc = info["hero_subtitle"]
    (OUT / f"{slug}.html").write_text(page(title_full, desc, "program-sub", body))


# ===== COMMUNITY =====
PARTNERS = [
    ("EPA Children's Day Committee", "baby", "An annual celebration of the children of East Palo Alto. The Committee organizes the beloved Children's Day, a community wide gathering of food, games, music, and resources, free for every family. We help underwrite supplies and help with on site health screenings."),
    ("EPA Senior Center", "heart-handshake", "The Senior Center is the heart of life for many of our elders. Daily meals, exercise classes, social gatherings, and benefits help. We partner on programming and on site health screenings, and we direct senior support funding to keep the doors open."),
    ("Ecumenical Hunger Program", "utensils", "EHP has been feeding East Palo Alto for over forty years. Groceries, prepared meals, holiday baskets, household goods. We support EHP through community grants and volunteer drives."),
    ("EPA Greyhounds", "trophy", "The Greyhounds run youth football and cheer for kids across East Palo Alto. More than a sports league, the Greyhounds are mentors, role models, and a second family for hundreds of young people each season."),
    ("Shule Mandela Academy", "book-open", "An African centered independent school rooted in East Palo Alto, Shule Mandela educates young people with a curriculum that honors their heritage. We support enrichment programming and connect students to scholarship pathways."),
    ("Ravenswood Little League", "circle-dot", "Baseball, softball, and the lessons that come with them. Ravenswood Little League keeps the diamonds full and the dugouts welcoming for every kid who wants to play. We help with equipment, registration scholarships, and field improvements."),
    ("EPA Teen Home", "home", "A safe, supportive transitional home for young people in East Palo Alto navigating instability. The Teen Home provides housing, structure, and adult support during one of the most fragile times in a young life."),
    ("EPA Boxing Club", "swords", "More than a gym. The Boxing Club is where many young men and women in East Palo Alto find discipline, mentorship, and a sense of purpose. We back their work with community grants and volunteer time."),
    ("Friends of the EPA Library", "library", "The library is one of the few free, welcoming, all ages spaces in town. Friends of the EPA Library raises funds for books, programs, and improvements. We partner on literacy events and support their fundraising."),
    ("Bayshore Kiwanis Club", "globe", "A volunteer civic organization that has supported East Palo Alto youth for decades. The Bayshore Kiwanis sponsors scholarships, youth events, and community service projects, and they show up every time."),
]

partner_cards = []
for name, icon, story in PARTNERS:
    partner_cards.append(f'''          <article class="partner-card-detail fade-in">
            <div class="partner-card-detail-icon"><i data-lucide="{icon}"></i></div>
            <h3>{name}</h3>
            <p>{story}</p>
          </article>''')
partners_html = "\n".join(partner_cards)

community_body = f'''{page_hero(
    "Our Network",
    "Community Partners",
    "We are proud to partner with ten organizations that share our commitment to building a healthier, stronger East Palo Alto.",
    variant="compact"
)}

    <section class="section">
      <div class="section-inner">
        <div class="partners-detail-grid">
{partners_html}
        </div>
      </div>
    </section>

    <section class="section section-forest">
      <div class="section-inner narrow" style="text-align:center;">
        <div class="fade-in">
          <span class="section-label">Become a Partner</span>
          <h2 class="section-title" style="margin-inline:auto;">Build With Us</h2>
          <p class="lede" style="margin-inline:auto;">If your organization serves East Palo Alto or East Menlo Park, we want to know you. Partnerships, funding, and shared programming are how this work multiplies.</p>
          <div class="cta-row" style="justify-content:center; margin-top:var(--space-6);">
            <a href="get-involved.html" class="btn btn-accent btn-lg">Partner With Us</a>
            <a href="contact.html" class="btn btn-outline btn-lg">Get in Touch</a>
          </div>
        </div>
      </div>
    </section>'''

(OUT / "community.html").write_text(page(
    "Community Partners | Drew Health Foundation",
    "We partner with ten community organizations across East Palo Alto and East Menlo Park, from the EPA Senior Center to Ecumenical Hunger Program, Shule Mandela Academy, and Bayshore Kiwanis Club.",
    "community",
    community_body
))


# ===== GET INVOLVED =====
involved_body = f'''{page_hero(
    "Make a Difference",
    "Get Involved",
    "There are many ways to support Drew Health Foundation and help us continue our mission of community care.",
    variant="compact"
)}

    <section class="section">
      <div class="section-inner">
        <div class="involve-grid fade-in">
          <div class="involve-card">
            <i data-lucide="heart" class="involve-icon"></i>
            <h3>Donate</h3>
            <p>Your tax deductible contribution directly supports health programs, scholarships, housing assistance, and community services across East Palo Alto.</p>
            <ul class="involve-list">
              <li><i data-lucide="check"></i>One time or monthly gifts</li>
              <li><i data-lucide="check"></i>501(c)(3) tax deductible</li>
              <li><i data-lucide="check"></i>100&#37; goes to programs</li>
            </ul>
            <a href="mailto:info@drewhealthfoundation.org?subject=Donation%20Inquiry" class="btn btn-primary" target="_blank" rel="noopener noreferrer">Make a Gift</a>
          </div>
          <div class="involve-card">
            <i data-lucide="hand-helping" class="involve-icon"></i>
            <h3>Volunteer</h3>
            <p>Join our team of dedicated volunteers and make a hands on difference in the lives of your neighbors. Health fairs, scholarship reviews, senior visits, youth mentorship, and more.</p>
            <ul class="involve-list">
              <li><i data-lucide="check"></i>Flexible time commitments</li>
              <li><i data-lucide="check"></i>Skills based and general roles</li>
              <li><i data-lucide="check"></i>All ages welcome</li>
            </ul>
            <a href="mailto:info@drewhealthfoundation.org?subject=Volunteer%20Inquiry" class="btn btn-outline" target="_blank" rel="noopener noreferrer">Join Us</a>
          </div>
          <div class="involve-card">
            <i data-lucide="handshake" class="involve-icon"></i>
            <h3>Partner</h3>
            <p>Organizations and businesses can partner with us to expand our reach and deepen community impact. Sponsorships, in kind support, and joint programming.</p>
            <ul class="involve-list">
              <li><i data-lucide="check"></i>Corporate sponsorships</li>
              <li><i data-lucide="check"></i>Nonprofit collaborations</li>
              <li><i data-lucide="check"></i>In kind donations</li>
            </ul>
            <a href="mailto:info@drewhealthfoundation.org?subject=Partnership%20Inquiry" class="btn btn-outline" target="_blank" rel="noopener noreferrer">Connect</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-forest">
      <div class="section-inner narrow" style="text-align:center;">
        <div class="fade-in">
          <span class="section-label">By the Numbers</span>
          <h2 class="section-title" style="margin-inline:auto;">Where Your Support Goes</h2>
          <div class="impact-tiles">
            <div class="impact-tile"><div class="impact-num">$25</div><p>Funds basic health screening supplies for one community member</p></div>
            <div class="impact-tile"><div class="impact-num">$100</div><p>Sponsors a youth athlete's full season with a partner league</p></div>
            <div class="impact-tile"><div class="impact-num">$500</div><p>Helps cover textbooks for one local college student</p></div>
            <div class="impact-tile"><div class="impact-num">$2,500</div><p>Underwrites a community grant to a local partner organization</p></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-stats">
      <div class="section-inner narrow" style="text-align:center;">
        <div class="fade-in">
          <span class="section-label">Tax Deductible</span>
          <h2 class="section-title" style="margin-inline:auto;">Drew Health Foundation is a 501(c)(3) nonprofit</h2>
          <p class="lede" style="margin-inline:auto;">EIN 94 1647797. Donations are tax deductible to the extent allowed by law. We will provide a written acknowledgement for every contribution.</p>
        </div>
      </div>
    </section>'''

(OUT / "get-involved.html").write_text(page(
    "Get Involved | Drew Health Foundation",
    "Donate, volunteer, or partner with Drew Health Foundation. Tax deductible contributions support health awareness, scholarships, housing, youth, and senior programs in East Palo Alto.",
    "involved",
    involved_body
))


# ===== CONTACT =====
contact_body = f'''{page_hero(
    "Reach Out",
    "Contact Us",
    "Questions about our programs, want to get involved, or need community resources? We would love to hear from you.",
    variant="compact"
)}

    <section class="section section-contact" aria-labelledby="contact-heading">
      <div class="section-inner">
        <div class="contact-grid">
          <div class="contact-info fade-in">
            <span class="section-label" style="color:var(--color-accent);">Get in Touch</span>
            <h2 id="contact-heading">Drew Health Foundation</h2>
            <p>We respond to messages within two business days. For urgent community needs, please call our office during business hours.</p>

            <div class="contact-detail"><i data-lucide="map-pin" class="contact-detail-icon"></i><p>PO Box 50997<br>East Palo Alto, CA 94303</p></div>
            <div class="contact-detail"><i data-lucide="phone" class="contact-detail-icon"></i><p><a href="tel:+16503281619">(650) 328 1619</a></p></div>
            <div class="contact-detail"><i data-lucide="mail" class="contact-detail-icon"></i><p><a href="mailto:info@drewhealthfoundation.org" target="_blank" rel="noopener noreferrer">info@drewhealthfoundation.org</a></p></div>
            <div class="contact-detail"><i data-lucide="clock" class="contact-detail-icon"></i><p>Monday through Friday<br>9:00 AM to 5:00 PM Pacific Time</p></div>
          </div>

          <div class="contact-form-wrap fade-in">
            <form class="contact-form" onsubmit="handleFormSubmit(event)">
              <div>
                <label for="form-name">Your Name</label>
                <input type="text" id="form-name" name="name" required autocomplete="name">
              </div>
              <div>
                <label for="form-email">Email Address</label>
                <input type="email" id="form-email" name="email" required autocomplete="email">
              </div>
              <div>
                <label for="form-subject">Subject</label>
                <select id="form-subject" name="subject" required>
                  <option value="">Choose a topic</option>
                  <option>General Inquiry</option>
                  <option>Donate</option>
                  <option>Volunteer</option>
                  <option>Partner</option>
                  <option>Scholarship Question</option>
                  <option>Housing Resource</option>
                  <option>Other</option>
                </select>
              </div>
              <div>
                <label for="form-message">Message</label>
                <textarea id="form-message" name="message" rows="5" required></textarea>
              </div>
              <button type="submit" class="btn btn-accent btn-lg">Send Message</button>
            </form>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="section-inner narrow" style="text-align:center;">
        <div class="fade-in">
          <span class="section-label">Privacy</span>
          <h2 class="section-title" style="margin-inline:auto;">Your information stays with us</h2>
          <p>Submissions to this form go to our team only. We do not sell, share, or rent your contact information. Health related questions submitted here are not a substitute for medical care, please consult a qualified healthcare provider for medical guidance.</p>
        </div>
      </div>
    </section>'''

(OUT / "contact.html").write_text(page(
    "Contact | Drew Health Foundation",
    "Reach Drew Health Foundation by phone at (650) 328 1619, by mail at PO Box 50997, East Palo Alto, CA 94303, or through our online contact form.",
    "contact",
    contact_body
))


print("Built", len(list(OUT.glob("*.html"))), "HTML pages")
for p in sorted(OUT.glob("*.html")):
    print(" -", p.name)
