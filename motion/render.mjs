// Render các phim chuyển động vào site/assets/video (MP4 H.264 + ảnh poster)
import { bundle } from '@remotion/bundler';
import { renderMedia, renderStill, selectComposition } from '@remotion/renderer';
import path from 'node:path';
import { mkdirSync } from 'node:fs';

const out = path.resolve('../site/assets/video');
mkdirSync(out, { recursive: true });
const only = process.argv[2];
const serveUrl = await bundle({ entryPoint: path.resolve('src/index.ts') });
const jobs = [
  { id: 'GrowthMap', file: 'growth-map', poster: 300 },
  { id: 'GrowthMapVertical', file: 'growth-map-vertical', poster: 300 },
  { id: 'StoryFilm', file: 'story-film', poster: 315 },
];
for (const j of jobs) {
  if (only && only !== j.id) continue;
  const composition = await selectComposition({ serveUrl, id: j.id });
  console.log('▶', j.id, composition.durationInFrames, 'frames');
  await renderMedia({
    composition, serveUrl, codec: 'h264', crf: 24, pixelFormat: 'yuv420p',
    outputLocation: `${out}/${j.file}.mp4`, concurrency: 6, x264Preset: 'slow',
  });
  await renderStill({ composition, serveUrl, frame: j.poster, output: `${out}/${j.file}-poster.jpg`, imageFormat: 'jpeg', jpegQuality: 82 });
}
console.log('done');
