/**
 * Main JavaScript for the affiliate niche site
 * Handles mobile navigation, smooth scroll, filters, and analytics
 */

(function() {
  'use strict';

  // ========================================
  // Mobile Navigation
  // ========================================
  function initMobileNav() {
    const navToggle = document.querySelector('.nav-toggle');
    const nav = document.querySelector('.nav');
    
    if (!navToggle || !nav) return;

    navToggle.addEventListener('click', function() {
      const expanded = this.getAttribute('aria-expanded') === 'true';
      this.setAttribute('aria-expanded', !expanded);
      nav.classList.toggle('nav-open');
      
      // Prevent body scroll when menu is open
      document.body.style.overflow = expanded ? '' : 'hidden';
    });

    // Close menu when clicking a link
    nav.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => {
        navToggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('nav-open');
        document.body.style.overflow = '';
      });
    });

    // Close menu on escape key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('nav-open')) {
        navToggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('nav-open');
        document.body.style.overflow = '';
        navToggle.focus();
      }
    });
  }

  // ========================================
  // Smooth Scroll for Anchor Links
  // ========================================
  function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
      anchor.addEventListener('click', function(e) {
        const targetId = this.getAttribute('href');
        if (targetId === '#') return;
        
        const target = document.querySelector(targetId);
        if (target) {
          e.preventDefault();
          const headerHeight = document.querySelector('.header')?.offsetHeight || 0;
          const targetPosition = target.getBoundingClientRect().top + window.pageYOffset - headerHeight - 20;
          
          window.scrollTo({
            top: targetPosition,
            behavior: 'smooth'
          });
          
          // Focus target for accessibility
          target.setAttribute('tabindex', '-1');
          target.focus({ preventScroll: true });
        }
      });
    });
  }

  // ========================================
  // Category Page Filters
  // ========================================
  function initCategoryFilters() {
    const filterForm = document.getElementById('filter-form');
    const applyBtn = document.getElementById('apply-filters');
    const clearBtn = document.getElementById('clear-filters');
    
    if (!filterForm) return;

    // Sync range inputs with number inputs
    const priceMin = document.getElementById('price-min');
    const priceMax = document.getElementById('price-max');
    const priceMinInput = document.getElementById('price-min-input');
    const priceMaxInput = document.getElementById('price-max-input');

    function syncInputs(range, input) {
      if (range && input) {
        range.addEventListener('input', () => { input.value = range.value; });
        input.addEventListener('input', () => { 
          const val = Math.min(Math.max(input.value, range.min), range.max);
          range.value = val;
          input.value = val;
        });
      }
    }

    syncInputs(priceMin, priceMinInput);
    syncInputs(priceMax, priceMaxInput);

    // Ensure min <= max
    if (priceMin && priceMax) {
      priceMin.addEventListener('input', () => {
        if (parseInt(priceMin.value) > parseInt(priceMax.value)) {
          priceMax.value = priceMin.value;
          if (priceMaxInput) priceMaxInput.value = priceMin.value;
        }
      });
      
      priceMax.addEventListener('input', () => {
        if (parseInt(priceMax.value) < parseInt(priceMin.value)) {
          priceMin.value = priceMax.value;
          if (priceMinInput) priceMinInput.value = priceMax.value;
        }
      });
    }

    // Apply filters
    if (applyBtn) {
      applyBtn.addEventListener('click', () => {
        const formData = new FormData(filterForm);
        const params = new URLSearchParams();
        
        for (const [key, value] of formData.entries()) {
          if (value) params.append(key, value);
        }
        
        // In a static site, this would filter client-side or redirect
        // For now, show feedback
        applyBtn.textContent = 'Aplicando...';
        applyBtn.disabled = true;
        
        setTimeout(() => {
          applyBtn.textContent = 'Aplicar Filtros';
          applyBtn.disabled = false;
          
          // Show active filters count
          const activeFilters = [...formData.entries()].filter(([,v]) => v).length;
          if (activeFilters > 0) {
            applyBtn.textContent = `Filtros aplicados (${activeFilters})`;
            applyBtn.classList.add('btn-secondary');
            applyBtn.classList.remove('btn-primary');
          }
        }, 500);
      });
    }

    // Clear filters
    if (clearBtn) {
      clearBtn.addEventListener('click', () => {
        filterForm.reset();
        if (priceMin) priceMin.value = priceMin.min;
        if (priceMax) priceMax.value = priceMax.max;
        if (priceMinInput) priceMinInput.value = priceMin?.min || 0;
        if (priceMaxInput) priceMaxInput.value = priceMax?.max || 1000;
        
        if (applyBtn) {
          applyBtn.textContent = 'Aplicar Filtros';
          applyBtn.classList.add('btn-primary');
          applyBtn.classList.remove('btn-secondary');
        }
      });
    }
  }

  // ========================================
  // Category Tab Navigation
  // ========================================
  function initCategoryTabs() {
    const tabs = document.querySelectorAll('.nav-tab');
    tabs.forEach(tab => {
      tab.addEventListener('click', function(e) {
        e.preventDefault();
        tabs.forEach(t => t.classList.remove('active'));
        this.classList.add('active');
        
        const targetId = this.getAttribute('data-tab');
        const target = document.getElementById(targetId);
        if (target) {
          const headerHeight = document.querySelector('.header')?.offsetHeight || 0;
          const navHeight = document.querySelector('.category-nav')?.offsetHeight || 0;
          const targetPosition = target.getBoundingClientRect().top + window.pageYOffset - headerHeight - navHeight - 20;
          
          window.scrollTo({
            top: targetPosition,
            behavior: 'smooth'
          });
        }
      });
    });
  }

  // ========================================
  // Affiliate Link Tracking
  // ========================================
  function initAffiliateTracking() {
    document.querySelectorAll('a[rel*="sponsored"]').forEach(link => {
      link.addEventListener('click', function() {
        const productName = this.closest('.product-card, .top-pick-card, .product-header')?.querySelector('h1, h3, .product-title')?.textContent?.trim() || 'unknown';
        const store = this.textContent.includes('Amazon') ? 'Amazon' : 
                     this.textContent.includes('El Corte Inglés') ? 'El Corte Inglés' : 'Other';
        
        // Send to analytics (replace with your analytics)
        if (typeof gtag !== 'undefined') {
          gtag('event', 'affiliate_click', {
            product_name: productName,
            store: store,
            url: this.href
          });
        }
        
        // Also log to console for debugging
        console.log('Affiliate click:', { productName, store, url: this.href });
      });
    });
  }

  // ========================================
  // Newsletter Form Handling
  // ========================================
  function initNewsletterForms() {
    document.querySelectorAll('.newsletter-form').forEach(form => {
      form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const emailInput = this.querySelector('input[type="email"]');
        const submitBtn = this.querySelector('button[type="submit"]');
        const email = emailInput?.value?.trim();
        
        if (!email || !email.includes('@')) {
          emailInput?.focus();
          return;
        }
        
        const originalText = submitBtn?.textContent;
        submitBtn.disabled = true;
        submitBtn.textContent = 'Suscribiendo...';
        
        try {
          // In a real implementation, send to your backend/email service
          // For static sites, use Netlify Forms, Formspree, or similar
          const response = await fetch(this.action || '/newsletter', {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: new URLSearchParams({ email, category: this.querySelector('[name="category"]')?.value || '' })
          });
          
          if (response.ok) {
            submitBtn.textContent = '¡Suscrito!';
            submitBtn.classList.remove('btn-primary');
            submitBtn.classList.add('btn-secondary');
            emailInput.value = '';
            
            setTimeout(() => {
              submitBtn.textContent = originalText;
              submitBtn.classList.remove('btn-secondary');
              submitBtn.classList.add('btn-primary');
              submitBtn.disabled = false;
            }, 3000);
          } else {
            throw new Error('Error en la suscripción');
          }
        } catch (error) {
          submitBtn.textContent = 'Error, intenta de nuevo';
          submitBtn.classList.add('btn-secondary');
          
          setTimeout(() => {
            submitBtn.textContent = originalText;
            submitBtn.classList.remove('btn-secondary');
            submitBtn.disabled = false;
          }, 3000);
        }
      });
    });
  }

  // ========================================
  // Price Chart Animation
  // ========================================
  function initPriceChart() {
    const priceChart = document.querySelector('.price-chart-svg');
    if (!priceChart) return;

    const priceLine = priceChart.querySelector('.price-line');
    if (!priceLine) return;

    // Animate line drawing on scroll into view
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const length = priceLine.getTotalLength();
          priceLine.style.strokeDasharray = length;
          priceLine.style.strokeDashoffset = length;
          priceLine.style.transition = 'stroke-dashoffset 1.5s ease-out';
          
          // Trigger animation
          requestAnimationFrame(() => {
            priceLine.style.strokeDashoffset = '0';
          });
          
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.5 });

    observer.observe(priceChart);
  }

  // ========================================
  // Lazy Load Images
  // ========================================
  function initLazyLoad() {
    if ('loading' in HTMLImageElement.prototype) {
      // Native lazy loading supported
      document.querySelectorAll('img[loading="lazy"]').forEach(img => {
        img.loading = 'lazy';
      });
    } else {
      // Fallback for older browsers
      const lazyImages = document.querySelectorAll('img[data-src]');
      const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
            imageObserver.unobserve(img);
          }
        });
      });
      
      lazyImages.forEach(img => imageObserver.observe(img));
    }
  }

  // ========================================
  // Scroll to Top Button
  // ========================================
  function initScrollToTop() {
    // Create button
    const btn = document.createElement('button');
    btn.className = 'scroll-to-top';
    btn.setAttribute('aria-label', 'Volver arriba');
    btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><path d="M18 15l-6-6-6 6"/></svg>';
    document.body.appendChild(btn);

    // Styles
    const style = document.createElement('style');
    style.textContent = `
      .scroll-to-top {
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        width: 48px;
        height: 48px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: var(--color-primary);
        color: var(--color-white);
        border: none;
        border-radius: var(--radius-full);
        cursor: pointer;
        opacity: 0;
        visibility: hidden;
        transform: translateY(20px);
        transition: all var(--transition-normal);
        z-index: var(--z-fixed);
        box-shadow: var(--shadow-lg);
      }
      .scroll-to-top.visible {
        opacity: 1;
        visibility: visible;
        transform: translateY(0);
      }
      .scroll-to-top:hover {
        background: var(--color-primary-hover);
        transform: translateY(-4px);
      }
      @media (max-width: 640px) {
        .scroll-to-top {
          bottom: 1rem;
          right: 1rem;
          width: 44px;
          height: 44px;
        }
      }
    `;
    document.head.appendChild(style);

    // Show/hide on scroll
    let scrollTimer;
    window.addEventListener('scroll', () => {
      clearTimeout(scrollTimer);
      scrollTimer = setTimeout(() => {
        if (window.pageYOffset > 300) {
          btn.classList.add('visible');
        } else {
          btn.classList.remove('visible');
        }
      }, 100);
    }, { passive: true });

    // Scroll to top on click
    btn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // ========================================
  // Copy Affiliate Link
  // ========================================
  function initCopyAffiliateLink() {
    document.querySelectorAll('[data-copy-affiliate]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const url = btn.dataset.copyAffiliate;
        try {
          await navigator.clipboard.writeText(url);
          const originalText = btn.textContent;
          btn.textContent = '¡Copiado!';
          btn.classList.add('btn-secondary');
          setTimeout(() => {
            btn.textContent = originalText;
            btn.classList.remove('btn-secondary');
          }, 2000);
        } catch (err) {
          console.error('Failed to copy:', err);
        }
      });
    });
  }

  // ========================================
  // Performance: Defer Non-Critical JS
  // ========================================
  function initDeferredScripts() {
    // Load third-party scripts after page load
    window.addEventListener('load', () => {
      // Example: Load analytics, chat widget, etc.
      // This is where you'd add Google Analytics, etc.
    });
  }

  // ========================================
  // Initialize All
  // ========================================
  function init() {
    // Core functionality
    initMobileNav();
    initSmoothScroll();
    initAffiliateTracking();
    initNewsletterForms();
    initPriceChart();
    initLazyLoad();
    initScrollToTop();
    initCopyAffiliateLink();
    initDeferredScripts();
    
    // Page-specific
    if (document.querySelector('.category-nav')) {
      initCategoryTabs();
      initCategoryFilters();
    }
  }

  // Run on DOM ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  // Export for testing
  window.SiteJS = {
    initMobileNav,
    initSmoothScroll,
    initCategoryFilters,
    initCategoryTabs,
    initAffiliateTracking,
    initNewsletterForms,
    initPriceChart,
    initLazyLoad,
    initScrollToTop,
    initCopyAffiliateLink
  };
})();