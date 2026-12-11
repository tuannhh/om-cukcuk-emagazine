/* E-magazine OM Nướng × MISA CukCuk — chuyển động & tương tác
   Thư viện: GSAP + ScrollTrigger + SplitText, Lenis (cuộn mượt) */
(() => {
  'use strict';
  // giữ dấu cách không ngắt (U+00A0) giữa âm tiết của từ ghép khi SplitText tách chữ
  const keepNbsp = (t) => t.replace(/[ \t\n\r]+/g, ' ');

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isMobile = () => matchMedia('(max-width: 760px)').matches;
  const hasGsap = typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined';

  /* ---------- chia sẻ (luôn chạy, kể cả khi thư viện lỗi) ---------- */
  const shareUrl = () => {
    const local = /^(localhost|127\.|192\.168\.)/.test(location.hostname) || location.protocol === 'file:';
    const canonical = $('link[rel="canonical"]')?.href;
    return local && canonical ? canonical : location.origin + location.pathname;
  };
  const toast = (msg) => {
    const t = $('[data-toast]');
    if (!t) return;
    t.textContent = msg;
    t.classList.add('is-show');
    clearTimeout(toast._t);
    toast._t = setTimeout(() => t.classList.remove('is-show'), 2200);
  };
  const share = async (kind) => {
    const url = shareUrl();
    if (kind === 'facebook') {
      const fb = `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`;
      if (isMobile()) window.open(fb, '_blank', 'noopener');
      else window.open(fb, 'fbshare', 'width=640,height=600,menubar=no,toolbar=no');
    } else if (kind === 'copy') {
      try {
        await navigator.clipboard.writeText(url);
        toast('Đã sao chép liên kết bài viết');
      } catch {
        prompt('Sao chép liên kết:', url);
      }
    } else if (kind === 'native' && navigator.share) {
      try {
        await navigator.share({ title: document.title, text: $('meta[property="og:description"]')?.content, url });
      } catch { /* người dùng huỷ */ }
    }
  };
  $$('[data-share]').forEach((b) => b.addEventListener('click', () => share(b.dataset.share)));
  if (navigator.share) $$('[data-share="native"]').forEach((b) => (b.hidden = false));

  /* ---------- màn chờ ---------- */
  const loader = $('.loader');
  let started = false;
  const start = () => {
    if (started) return;
    started = true;
    loader?.classList.add('is-done');
    heroIntro();
  };
  window.addEventListener('load', () => setTimeout(start, 250));
  setTimeout(start, 2600);

  /* ---------- video: chọn bản ngang/dọc, tự phát khi thấy ---------- */
  const setupAutoVideos = () => {
    $$('video[data-autoplay]').forEach((v) => {
      const pick = () => {
        const m = isMobile();
        const src = m ? v.dataset.srcMobile : v.dataset.srcDesktop;
        const poster = m ? v.dataset.posterMobile : v.dataset.posterDesktop;
        if (v.dataset.current === src) return;
        v.dataset.current = src;
        v.poster = poster;
        v.src = src;
      };
      pick();
      matchMedia('(max-width: 760px)').addEventListener('change', pick);
      v.loop = true;
      new IntersectionObserver(
        ([e]) => {
          if (e.isIntersecting && e.intersectionRatio > 0.45) {
            if (v.paused) v.play().catch(() => {});
          } else if (!v.paused) v.pause();
        },
        { threshold: [0, 0.45, 0.8] }
      ).observe(v);
    });

    const film = $('[data-film]');
    const btn = $('[data-film-play]');
    if (film && btn) {
      btn.addEventListener('click', () => {
        film.controls = true;
        film.play();
        film.closest('.film__frame').classList.add('is-playing');
      });
      film.addEventListener('ended', () => film.closest('.film__frame').classList.remove('is-playing'));
    }
  };
  setupAutoVideos();

  /* ---------- than hồng bay trong hero ---------- */
  const embers = () => {
    const c = $('[data-embers]');
    if (!c || reduce) return;
    const ctx = c.getContext('2d');
    let w, h, dpr, parts, running = true;
    const N = () => (isMobile() ? 26 : 60);
    const make = (initial) => ({
      x: Math.random() * w,
      y: initial ? Math.random() * h : h + 20,
      r: 1 + Math.random() * 3.2,
      v: 0.35 + Math.random() * 1.1,
      drift: Math.random() * Math.PI * 2,
      hue: Math.random() > 0.5 ? '242,169,59' : '232,102,46',
    });
    const size = () => {
      dpr = Math.min(devicePixelRatio || 1, 2);
      w = c.clientWidth; h = c.clientHeight;
      c.width = w * dpr; c.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      parts = Array.from({ length: N() }, () => make(true));
    };
    size();
    addEventListener('resize', size);
    new IntersectionObserver(([e]) => (running = e.isIntersecting)).observe(c);
    const tick = (t) => {
      requestAnimationFrame(tick);
      if (!running) return;
      ctx.clearRect(0, 0, w, h);
      for (const p of parts) {
        p.y -= p.v;
        p.x += Math.sin(t / 900 + p.drift) * 0.35;
        if (p.y < -20) Object.assign(p, make(false));
        const life = Math.min(1, p.y / h);
        const a = (0.35 + 0.65 * Math.abs(Math.sin(t / 260 + p.drift))) * life;
        const g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 4);
        g.addColorStop(0, `rgba(${p.hue},${a})`);
        g.addColorStop(1, `rgba(${p.hue},0)`);
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r * 4, 0, Math.PI * 2);
        ctx.fill();
      }
    };
    requestAnimationFrame(tick);
  };
  embers();

  /* ---------- đồng hồ (vạch) ---------- */
  const ticks = $('.clock__ticks');
  if (ticks) {
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      const l = document.createElementNS('http://www.w3.org/2000/svg', 'line');
      l.setAttribute('x1', 50 + Math.sin(a) * 36); l.setAttribute('y1', 50 - Math.cos(a) * 36);
      l.setAttribute('x2', 50 + Math.sin(a) * 41); l.setAttribute('y2', 50 - Math.cos(a) * 41);
      ticks.appendChild(l);
    }
  }

  /* ---------- menu ---------- */
  const menu = $('[data-menu]');
  const openMenu = (o) => {
    menu.classList.toggle('is-open', o);
    menu.setAttribute('aria-hidden', String(!o));
    if (o) lenis?.stop(); else lenis?.start();
  };
  $('[data-menu-open]')?.addEventListener('click', () => openMenu(true));
  $('[data-menu-close]')?.addEventListener('click', () => openMenu(false));
  addEventListener('keydown', (e) => e.key === 'Escape' && openMenu(false));

  let lenis = null;
  const goTo = (hash) => {
    const el = $(hash);
    if (!el) return;
    if (lenis) lenis.scrollTo(el, { offset: hash === '#top' ? 0 : -10, duration: 1.4 });
    else el.scrollIntoView({ behavior: 'smooth' });
  };
  $$('a[href^="#"]').forEach((a) =>
    a.addEventListener('click', (e) => {
      const h = a.getAttribute('href');
      if (h.length < 2) return;
      e.preventDefault();
      if (a.hasAttribute('data-menu-link')) openMenu(false);
      setTimeout(() => goTo(h), a.hasAttribute('data-menu-link') ? 350 : 0);
    })
  );

  /* ---------- không có GSAP hoặc giảm chuyển động: hiện tất cả ---------- */
  function showAll() {
    document.documentElement.classList.remove('js');
    $$('.receipt__lines li, .receipt__check').forEach((e) => (e.style.cssText = 'opacity:1;transform:none'));
  }
  function heroIntro() {
    if (!hasGsap || reduce) return showAll();
    const g = window.gsap;
    const tl = g.timeline({ defaults: { ease: 'expo.out' } });
    let words = [];
    if (window.SplitText) {
      const st = new window.SplitText('[data-hero-title] .l', { type: 'words', mask: 'words', wordDelimiter: ' ', reduceWhiteSpace: false, prepareText: keepNbsp });
      words = st.words;
    }
    tl.fromTo('.arch', { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.6, ease: 'expo.inOut', clearProps: 'clipPath' }, 0)
      .from('.arch img', { scale: 1.4, duration: 2.2 }, 0)
      .fromTo('[data-hero-in]', { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 1.2, stagger: 0.12 }, 0.35)
      .from(words, { yPercent: 110, duration: 1.2, stagger: 0.05 }, 0.45)
      .to('.num10 path', { strokeDashoffset: 0, duration: 1, ease: 'power2.inOut' }, 1.4)
      .from('.float', { opacity: 0, scale: 0.4, rotate: (i) => [-30, 25, -20, 30][i], duration: 1.4, stagger: 0.1, ease: 'back.out(1.6)' }, 0.9)
      .from('.badge-10', { scale: 0, rotate: -90, duration: 1, ease: 'back.out(2)' }, 1.3)
      .from('.scroll-cue', { opacity: 0, y: 20, duration: 1 }, 1.6);
  }

  if (!hasGsap || reduce) {
    showAll();
    return;
  }

  const gsap = window.gsap;
  const ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);
  if (window.SplitText) gsap.registerPlugin(window.SplitText);

  /* ---------- cuộn mượt ---------- */
  if (window.Lenis) {
    lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true });
    lenis.on('scroll', ST.update);
    window.__lenis = lenis; // tiện kiểm thử
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }

  /* ---------- thanh tiến độ + thanh trên ---------- */
  const bar = $('[data-progress]');
  const barM = $('[data-progress-m]');
  const topbar = $('[data-topbar]');
  const mbar = $('[data-mbar]');
  ST.create({
    start: 0,
    end: 'max',
    onUpdate: (s) => {
      bar.style.transform = barM.style.transform = `scaleX(${s.progress})`;
      const y = s.scroll();
      topbar.classList.toggle('is-solid', y > 40);
      topbar.classList.toggle('is-hidden', s.direction > 0 && y > window.innerHeight * 0.9 && !menu.classList.contains('is-open'));
      mbar?.classList.toggle('is-show', y > window.innerHeight * 0.7);
    },
  });

  /* chương đang đọc */
  $$('[data-chapter]').forEach((sec) => {
    ST.create({
      trigger: sec,
      start: 'top 50%',
      end: 'bottom 50%',
      onToggle: ({ isActive }) => {
        if (!isActive) return;
        $$('[data-nav]').forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === `#${sec.id}`));
      },
    });
  });
  ST.create({ trigger: '#hero', start: 'top top', end: 'bottom 40%', onEnter: () => $$('[data-nav]').forEach((a) => a.classList.remove('is-active')), onEnterBack: () => $$('[data-nav]').forEach((a) => a.classList.remove('is-active')) });

  /* ---------- hero: parallax lớp nổi ---------- */
  $$('.float').forEach((f) => {
    gsap.to(f, { y: () => Number(f.dataset.float) * (isMobile() ? 1 : 2.2), ease: 'none', scrollTrigger: { trigger: '#hero', start: 'top top', end: 'bottom top', scrub: true } });
  });
  gsap.to('.hero__text', { yPercent: -18, opacity: 0.2, ease: 'none', scrollTrigger: { trigger: '#hero', start: 'top top', end: 'bottom top', scrub: true } });
  if (matchMedia('(hover: hover)').matches) {
    const art = $('[data-hero-art]');
    const qx = $$('.float').map((f) => gsap.quickTo(f, 'x', { duration: 1.2, ease: 'power3' }));
    addEventListener('mousemove', (e) => {
      const nx = e.clientX / innerWidth - 0.5;
      qx.forEach((q, i) => q(nx * [40, -50, 70, -60][i]));
    });
    art && gsap.set(art, { transformPerspective: 900 });
  }

  /* ---------- hiện dần ---------- */
  ST.batch('[data-reveal]', {
    start: 'top 88%',
    onEnter: (els) => gsap.to(els, { opacity: 1, y: 0, duration: 1.1, stagger: 0.12, ease: 'expo.out', overwrite: true }),
  });

  /* tiêu đề tách chữ */
  if (window.SplitText) {
    document.fonts.ready.then(() => {
      $$('[data-split]').forEach((h) => {
        const st = new window.SplitText(h, { type: 'words', mask: 'words', wordDelimiter: ' ', reduceWhiteSpace: false, prepareText: keepNbsp });
        gsap.from(st.words, { yPercent: 110, duration: 1.2, stagger: 0.045, ease: 'expo.out', scrollTrigger: { trigger: h, start: 'top 85%' } });
      });
      $$('[data-split-lines]').forEach((p) => {
        // autoSplit: tách dòng lại khi đổi khổ màn hình (xoay máy, kéo cửa sổ) để chữ không kẹt ở bề ngang cũ
        new window.SplitText(p, {
          type: 'lines', mask: 'lines', wordDelimiter: ' ', reduceWhiteSpace: false, prepareText: keepNbsp, autoSplit: true,
          onSplit: (self) => gsap.from(self.lines, { yPercent: 105, duration: 1.3, stagger: 0.1, ease: 'expo.out', scrollTrigger: { trigger: p, start: 'top 82%' } }),
        });
      });
      ST.refresh();
    });
  }

  /* ---------- đếm số ---------- */
  const fmt = (n, el) => {
    if (el.dataset.format === 'vi') return Math.round(n).toLocaleString('vi-VN');
    const s = String(Math.round(n));
    return el.dataset.pad ? s.padStart(Number(el.dataset.pad), '0') : s;
  };
  $$('[data-count]').forEach((el) => {
    const obj = { v: Number(el.dataset.countFrom || 0) };
    const dots = el.closest('.stat')?.querySelectorAll('.stat__dots i');
    gsap.to(obj, {
      v: Number(el.dataset.count),
      duration: 2.2,
      ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 85%' },
      onUpdate: () => {
        el.textContent = fmt(obj.v, el);
        dots?.forEach((d, i) => d.classList.toggle('on', i < Math.round(obj.v)));
      },
    });
  });
  gsap.to('.stat__spark path', { strokeDashoffset: 0, duration: 2, ease: 'power2.out', scrollTrigger: { trigger: '.stats', start: 'top 80%' } });
  gsap.to('.stat__ring circle', { strokeDashoffset: 0, duration: 2, ease: 'power2.out', scrollTrigger: { trigger: '.stats', start: 'top 80%' } });

  /* ---------- ảnh mở rộng toàn màn ---------- */
  const expand = $('[data-expand]');
  if (expand) {
    const frame = $('.expand__frame', expand);
    const img = $('img', expand);
    const from = () => (isMobile() ? 'inset(10% 8% 10% 8% round 26px)' : 'inset(14% 22% 14% 22% round 40px)');
    gsap.fromTo(frame, { clipPath: from }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', ease: 'none', scrollTrigger: { trigger: expand, start: 'top 85%', end: 'center center', scrub: true, invalidateOnRefresh: true } });
    gsap.fromTo(img, { scale: 1.25 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: expand, start: 'top bottom', end: 'bottom top', scrub: true } });
  }

  /* ---------- hành trình chọn CukCuk ---------- */
  const journey = $('[data-journey]');
  if (journey) {
    gsap.to(journey, { '--p': 1, ease: 'none', scrollTrigger: { trigger: journey, start: 'top 80%', end: 'bottom 55%', scrub: true } });
    gsap.from($$('li', journey), { y: 30, opacity: 0, stagger: 0.15, duration: 1, ease: 'expo.out', scrollTrigger: { trigger: journey, start: 'top 80%' } });
  }

  /* ---------- tính năng: ảnh đổi theo đoạn chữ (desktop) ---------- */
  const feats = $$('[data-feature]');
  const fimgs = $$('[data-feature-img]');
  const ftabs = $$('.features__tabs i');
  const activate = (i) => {
    feats.forEach((f, k) => f.classList.toggle('is-active', k === i));
    fimgs.forEach((f, k) => f.classList.toggle('is-active', k === i));
    ftabs.forEach((f, k) => f.classList.toggle('is-active', k === i));
  };
  feats.forEach((f, i) => ST.create({ trigger: f, start: 'top 60%', end: 'bottom 60%', onToggle: (s) => s.isActive && activate(i) }));
  activate(0);

  /* ---------- sơ đồ kết nối MISA CukCuk (mục C): dựng dần khi lần đầu xuất hiện ---------- */
  $$('[data-eco2]').forEach((el) => {
    const desk = el.matches('[data-feature-img]');
    const q = (s) => el.querySelectorAll(s);
    const tl = gsap.timeline({ paused: true, defaults: { ease: 'expo.out' } });
    tl.from(q('.e-ring'), { scale: 0.4, opacity: 0, transformOrigin: '50% 50%', duration: 1.2, stagger: 0.1 })
      .from(q('.e-hub'), { scale: 0.3, opacity: 0, transformOrigin: '50% 50%', duration: 0.9, ease: 'back.out(1.8)' }, 0.1)
      .from(q('.e-pc'), { y: -24, opacity: 0, duration: 0.8, stagger: 0.09 }, 0.25)
      .from(q('.e-chip:not(.e-chip--hl)'), { scale: 0.5, opacity: 0, transformOrigin: '50% 50%', duration: 0.7, stagger: 0.06, ease: 'back.out(1.7)' }, 0.45)
      .from(q('.e-ln'), { opacity: 0, duration: 0.8, stagger: 0.03 }, 0.5)
      .from(q('.e-chip--hl'), { scale: 0.6, opacity: 0, transformOrigin: '50% 50%', duration: 0.8, ease: 'back.out(2)' }, 0.9)
      .from(q('.e-bt'), { y: 26, opacity: 0, duration: 0.8, stagger: 0.07 }, 1.0)
      .from(q('.e-pk, .e-lb, .e-hubt'), { opacity: 0, duration: 0.6 }, 1.3);
    if (reduce) { tl.progress(1); return; }
    const trig = desk ? $('[data-feature="2"]') : el;
    ST.create({ trigger: trig, start: desk ? 'top 60%' : 'top 82%', once: true, onEnter: () => tl.play() });
  });

  /* ---------- hệ sinh thái ---------- */
  // .eco__node được căn giữa bằng CSS transform: GSAP sẽ "đóng băng" translate theo px lúc tải trang
  // → xoay màn hình/đổi cỡ làm thẻ lệch. Xong hiệu ứng thì trả transform lại cho CSS.
  gsap.from('.eco__node', { scale: 0.6, opacity: 0, duration: 1, stagger: 0.12, ease: 'back.out(1.7)', clearProps: 'transform,translate,rotate,scale,opacity', scrollTrigger: { trigger: '[data-eco]', start: 'top 70%' } });
  gsap.from('.eco__lines path', { opacity: 0, duration: 1, stagger: 0.1, scrollTrigger: { trigger: '[data-eco]', start: 'top 65%' } });

  /* ---------- hoá đơn in từng dòng ---------- */
  const receipt = $('[data-receipt]');
  if (receipt) {
    const tl = gsap.timeline({ scrollTrigger: { trigger: receipt, start: 'top 70%' } });
    tl.from('.receipt', { y: 60, opacity: 0, rotate: 6, duration: 1, ease: 'expo.out' })
      .to('.receipt__lines li', { opacity: 1, y: 0, duration: 0.45, stagger: 0.22, ease: 'power2.out' }, '-=0.4')
      .add(() => $$('.receipt__lines li[data-vat="10"]').forEach((l) => l.classList.add('is-hl')))
      .fromTo('.receipt__lines li[data-vat="10"] em', { scale: 1 }, { scale: 1.18, yoyo: true, repeat: 3, duration: 0.18 })
      .to('.receipt__check', { opacity: 1, scale: 1, duration: 0.7, ease: 'back.out(2)' });
  }

  /* ---------- đồng hồ đêm muộn ---------- */
  const clock = $('[data-clock]');
  if (clock) {
    // 18:00 → 23:40 theo cuộn
    const st = { trigger: clock.closest('.night'), start: 'top 80%', end: 'bottom 30%', scrub: 0.6 };
    // SVG: phải xoay quanh tâm mặt đồng hồ bằng svgOrigin (GSAP bỏ qua transform-origin của CSS)
    gsap.fromTo('.clock__h', { rotation: 180, svgOrigin: '50 50' }, { rotation: 350, svgOrigin: '50 50', ease: 'none', scrollTrigger: st });
    gsap.fromTo('.clock__m', { rotation: 0, svgOrigin: '50 50' }, { rotation: 360 * 5 + 240, svgOrigin: '50 50', ease: 'none', scrollTrigger: st });
  }

  /* ---------- dòng thời gian ---------- */
  const tlEl = $('[data-timeline]');
  if (tlEl) {
    const items = $$('li', tlEl);
    const fill = $('.timeline__bar i', tlEl);
    ST.matchMedia({
      '(min-width: 761px)': () => {
        gsap.fromTo(fill, { scaleX: 0 }, {
          scaleX: 1, ease: 'none',
          scrollTrigger: { trigger: tlEl, start: 'top 80%', end: 'bottom 50%', scrub: true, onUpdate: (s) => items.forEach((li, i) => li.classList.toggle('is-on', s.progress >= i / (items.length - 1) - 0.02)) },
        });
      },
      '(max-width: 760px)': () => {
        gsap.fromTo(fill, { scaleY: 0 }, {
          scaleY: 1, ease: 'none',
          scrollTrigger: { trigger: tlEl, start: 'top 75%', end: 'bottom 55%', scrub: true, onUpdate: (s) => items.forEach((li, i) => li.classList.toggle('is-on', s.progress >= i / (items.length - 1) - 0.02)) },
        });
      },
    });
  }

  /* ---------- dải ảnh cuộn ngang (desktop: ghim + trượt) ---------- */
  const strip = $('[data-strip]');
  if (strip) {
    ST.matchMedia({
      '(min-width: 761px)': () => {
        const track = $('[data-strip-track]', strip);
        const dist = () => track.scrollWidth - innerWidth;
        gsap.to(track, {
          x: () => -dist(),
          ease: 'none',
          scrollTrigger: { trigger: strip, start: 'top top', end: () => `+=${dist()}`, pin: true, scrub: 0.8, invalidateOnRefresh: true, anticipatePin: 1 },
        });
      },
    });
  }

  /* ---------- kết ---------- */
  gsap.fromTo('[data-parallax-bg] img', { yPercent: -8, scale: 1.12 }, { yPercent: 6, scale: 1, ease: 'none', scrollTrigger: { trigger: '.finale', start: 'top bottom', end: 'bottom top', scrub: true } });
  gsap.from('.cta__card', { y: 60, opacity: 0, duration: 1.1, stagger: 0.15, ease: 'expo.out', scrollTrigger: { trigger: '.cta', start: 'top 88%' } });

  /* ảnh tải xong thì tính lại vị trí */
  addEventListener('load', () => ST.refresh());
  let rt;
  const softRefresh = () => { clearTimeout(rt); rt = setTimeout(() => ST.refresh(), 300); };
  $$('img[loading="lazy"]').forEach((img) => img.addEventListener('load', softRefresh, { once: true }));
})();
