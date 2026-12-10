import React from 'react';
import { AbsoluteFill, random, useCurrentFrame, useVideoConfig } from 'remotion';
import { noise2D } from '@remotion/noise';
import { C } from './theme';

// Đốm than hồng bay lên — chữ ký thị giác của "nướng"
export const Embers: React.FC<{ count?: number; seed?: string; opacity?: number }> = ({
  count = 46,
  seed = 'om',
  opacity = 1,
}) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', opacity }}>
      {new Array(count).fill(0).map((_, i) => {
        const r = (k: string) => random(`${seed}-${i}-${k}`);
        const speed = 0.6 + r('s') * 1.6;
        const life = height + 200;
        const y = height + 60 - ((frame * speed * 3 + r('o') * life) % life);
        const x = r('x') * width + noise2D(seed + i, frame / 90, i) * 60;
        const size = 2 + r('z') * 6;
        const flicker = 0.45 + 0.55 * Math.abs(noise2D('f' + i, frame / 12, 0));
        const color = r('c') > 0.5 ? C.amber : C.ember;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: x,
              top: y,
              width: size,
              height: size,
              borderRadius: '50%',
              background: color,
              opacity: flicker * (y / height),
              boxShadow: `0 0 ${size * 3}px ${size}px ${color}66`,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};
