// Sao chép thư viện chuyển động vào site/ (site là thư mục tĩnh deploy Netlify)
import { copyFileSync, mkdirSync } from 'node:fs';
const out = 'site/assets/js/vendor';
mkdirSync(out, { recursive: true });
const files = [
  ['node_modules/gsap/dist/gsap.min.js', 'gsap.min.js'],
  ['node_modules/gsap/dist/ScrollTrigger.min.js', 'ScrollTrigger.min.js'],
  ['node_modules/gsap/dist/SplitText.min.js', 'SplitText.min.js'],
  ['node_modules/lenis/dist/lenis.min.js', 'lenis.min.js'],
];
for (const [src, dst] of files) copyFileSync(src, `${out}/${dst}`);
console.log('vendor ok:', files.map((f) => f[1]).join(', '));
