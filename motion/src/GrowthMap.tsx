import React from 'react';
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import { C, FONT } from './theme';
import { ensureFonts } from './fonts';

ensureFonts();

type Pt = { x: number; y: number };

// Vị trí minh hoạ (không phải toạ độ thật) — 10 chi nhánh quanh một đầu mối
const NODES: [number, number][] = [
  [-0.62, -0.38],
  [-0.18, -0.8],
  [0.4, -0.66],
  [0.82, -0.2],
  [0.72, 0.44],
  [0.26, 0.82],
  [-0.3, 0.72],
  [-0.82, 0.3],
  [-0.98, -0.04],
  [0.98, 0.14],
];
const NEXT: [number, number] = [0.86, -0.86]; // cơ sở thứ 11 sắp mở
const APPEAR = [24, 34, 44, 54, 120, 138, 156, 174, 192, 210];
const NEXT_AT = 246;

const quad = (a: Pt, c: Pt, b: Pt, t: number): Pt => ({
  x: (1 - t) ** 2 * a.x + 2 * (1 - t) * t * c.x + t ** 2 * b.x,
  y: (1 - t) ** 2 * a.y + 2 * (1 - t) * t * c.y + t ** 2 * b.y,
});

export const GrowthMap: React.FC<{ vertical?: boolean }> = ({ vertical = false }) => {
  const frame = useCurrentFrame();
  const { fps, width, height, durationInFrames } = useVideoConfig();

  const center: Pt = vertical ? { x: width / 2, y: height * 0.63 } : { x: width * 0.69, y: height * 0.53 };
  const rx = vertical ? 420 : 470;
  const ry = vertical ? 470 : 380;
  const toPx = ([nx, ny]: [number, number]): Pt => ({ x: center.x + nx * rx, y: center.y + ny * ry });

  const count = APPEAR.filter((f) => frame >= f).length;
  const lastChange = [...APPEAR].reverse().find((f) => frame >= f) ?? 0;
  const bump = spring({ frame: frame - lastChange, fps, config: { damping: 9, stiffness: 180 } });

  const hubIn = spring({ frame: frame - 6, fps, config: { damping: 12 } });
  const titleIn = interpolate(frame, [0, 26], [0, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const years = interpolate(frame, [60, 230], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const river = interpolate(frame, [0, 70], [1, 0], { extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });

  const textBox = vertical
    ? { left: 90, top: 120, width: width - 180 }
    : { left: 120, top: 170, width: 800 };

  return (
    <AbsoluteFill style={{ background: C.paper, fontFamily: FONT.body, color: C.ink }}>
      {/* lưới chấm nền */}
      <AbsoluteFill
        style={{
          backgroundImage: `radial-gradient(${C.beige} 1.6px, transparent 1.6px)`,
          backgroundSize: '34px 34px',
          opacity: 0.7,
        }}
      />
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse at ${(center.x / width) * 100}% ${(center.y / height) * 100}%, ${C.blue}14 0%, transparent 55%)`,
        }}
      />

      <svg width={width} height={height} style={{ position: 'absolute', inset: 0 }}>
        <defs>
          <linearGradient id="link" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor={C.green} />
            <stop offset="1" stopColor={C.blue} />
          </linearGradient>
        </defs>
        {/* dòng sông cách điệu */}
        <path
          d={
            vertical
              ? `M ${-40} ${height * 0.5} C ${width * 0.4} ${height * 0.56}, ${width * 0.2} ${height * 0.8}, ${width * 0.7} ${height * 0.86} S ${width + 60} ${height * 0.98}, ${width + 60} ${height * 0.98}`
              : `M ${width * 0.3} ${-40} C ${width * 0.52} ${height * 0.3}, ${width * 0.44} ${height * 0.62}, ${width * 0.78} ${height * 0.78} S ${width + 60} ${height * 1.05}, ${width + 60} ${height * 1.05}`
          }
          fill="none"
          stroke={C.beige}
          strokeWidth={vertical ? 46 : 54}
          strokeLinecap="round"
          pathLength={1}
          strokeDasharray="1"
          strokeDashoffset={river}
          opacity={0.8}
        />
        {NODES.map((n, i) => {
          const a = toPx(n);
          const b = center;
          const mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
          const dx = b.x - a.x;
          const dy = b.y - a.y;
          const c = { x: mid.x - dy * 0.22, y: mid.y + dx * 0.22 };
          const draw = interpolate(frame, [APPEAR[i] + 4, APPEAR[i] + 26], [1, 0], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
            easing: Easing.out(Easing.cubic),
          });
          if (frame < APPEAR[i]) return null;
          const pulses = [0, 0.5];
          return (
            <g key={i}>
              <path
                d={`M ${a.x} ${a.y} Q ${c.x} ${c.y} ${b.x} ${b.y}`}
                fill="none"
                stroke="url(#link)"
                strokeWidth={3}
                strokeLinecap="round"
                pathLength={1}
                strokeDasharray="1"
                strokeDashoffset={draw}
                opacity={0.75}
              />
              {draw < 0.05 &&
                pulses.map((p) => {
                  const t = (((frame - APPEAR[i]) / 70 + p + i * 0.13) % 1 + 1) % 1;
                  const q = quad(a, c, b, Easing.inOut(Easing.quad)(t));
                  return <circle key={p} cx={q.x} cy={q.y} r={6} fill={C.blue} opacity={Math.sin(t * Math.PI)} />;
                })}
            </g>
          );
        })}
        {/* nối cơ sở thứ 11 (sắp mở) về MISA CukCuk: nét đứt màu cam */}
        {frame >= NEXT_AT &&
          (() => {
            const a = toPx(NEXT);
            const b = center;
            const mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
            const c = { x: mid.x + (b.y - a.y) * 0.14, y: mid.y - (b.x - a.x) * 0.14 }; // uốn ngược chiều để né cơ sở 3
            const d = `M ${a.x} ${a.y} Q ${c.x} ${c.y} ${b.x} ${b.y}`;
            const draw = interpolate(frame, [NEXT_AT + 2, NEXT_AT + 30], [1, 0], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
              easing: Easing.out(Easing.cubic),
            });
            const t = (((frame - NEXT_AT) / 60) % 1 + 1) % 1;
            const q = quad(b, c, a, Easing.inOut(Easing.quad)(t));
            return (
              <g>
                <mask id="m11" maskUnits="userSpaceOnUse" x={0} y={0} width={width} height={height}>
                  <path d={d} fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={draw} />
                </mask>
                <path d={d} fill="none" stroke={C.amber} strokeWidth={3} strokeLinecap="round" strokeDasharray="10 11" strokeDashoffset={-frame * 0.9} mask="url(#m11)" />
                {draw < 0.05 && <circle cx={q.x} cy={q.y} r={6} fill={C.amber} opacity={Math.sin(t * Math.PI)} />}
              </g>
            );
          })()}
      </svg>

      {/* chi nhánh */}
      {NODES.map((n, i) => {
        const p = toPx(n);
        const s = spring({ frame: frame - APPEAR[i], fps, config: { damping: 10, stiffness: 160 } });
        const ring = ((frame - APPEAR[i]) % 60) / 60;
        if (frame < APPEAR[i]) return null;
        return (
          <div key={i} style={{ position: 'absolute', left: p.x, top: p.y, transform: `translate(-50%,-50%) scale(${s})` }}>
            <div
              style={{
                position: 'absolute',
                left: '50%',
                top: '50%',
                width: 44,
                height: 44,
                marginLeft: -22,
                marginTop: -22,
                borderRadius: '50%',
                border: `2px solid ${C.green}`,
                transform: `scale(${1 + ring * 1.6})`,
                opacity: 1 - ring,
              }}
            />
            <div
              style={{
                width: 44,
                height: 44,
                borderRadius: '50%',
                background: C.green,
                color: '#fff',
                display: 'grid',
                placeItems: 'center',
                fontFamily: FONT.display,
                fontWeight: 700,
                fontSize: 22,
                boxShadow: `0 10px 24px ${C.green}55`,
              }}
            >
              {i + 1}
            </div>
            {i === 0 && (
              <div
                style={{
                  position: 'absolute',
                  left: vertical ? -230 : -170,
                  top: -66,
                  whiteSpace: 'nowrap',
                  background: '#fff',
                  borderRadius: 999,
                  padding: '10px 18px',
                  fontSize: 22,
                  fontWeight: 700,
                  color: C.deep,
                  boxShadow: '0 8px 24px rgba(0,0,0,.08)',
                  opacity: interpolate(frame, [APPEAR[0] + 10, APPEAR[0] + 24], [0, 1], { extrapolateRight: 'clamp' }),
                }}
              >
                Cơ sở đầu tiên · Hoàng Văn Thụ
              </div>
            )}
          </div>
        );
      })}

      {/* cơ sở thứ 11 */}
      {frame >= NEXT_AT && (
        <div
          style={{
            position: 'absolute',
            left: toPx(NEXT).x,
            top: toPx(NEXT).y,
            transform: `translate(-50%,-50%) scale(${spring({ frame: frame - NEXT_AT, fps, config: { damping: 12 } })})`,
          }}
        >
          <div
            style={{
              width: 52,
              height: 52,
              borderRadius: '50%',
              border: `3px dashed ${C.amber}`,
              display: 'grid',
              placeItems: 'center',
              fontFamily: FONT.display,
              fontWeight: 800,
              color: C.amber,
              fontSize: 22,
              background: '#fff',
              transform: `rotate(${frame * 1.5}deg)`,
            }}
          >
            <span style={{ transform: `rotate(${-frame * 1.5}deg)` }}>11</span>
          </div>
          <div
            style={{
              position: 'absolute',
              right: vertical ? -12 : 64,
              top: vertical ? -62 : -6,
              whiteSpace: 'nowrap',
              background: C.amber,
              color: '#fff',
              borderRadius: 999,
              padding: '10px 18px',
              fontSize: 21,
              fontWeight: 700,
            }}
          >
            Sắp mở cơ sở thứ 11
          </div>
        </div>
      )}

      {/* đầu mối MISA CukCuk */}
      <div
        style={{
          position: 'absolute',
          left: center.x,
          top: center.y,
          transform: `translate(-50%,-50%) scale(${hubIn})`,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          gap: 14,
        }}
      >
        <div
          style={{
            width: 132,
            height: 132,
            borderRadius: 38,
            background: `linear-gradient(160deg, #3990FF, ${C.blue2})`,
            display: 'grid',
            placeItems: 'center',
            boxShadow: `0 0 0 ${10 + 8 * Math.sin(frame / 8)}px ${C.blue}22, 0 24px 60px ${C.blue2}66`,
          }}
        >
          <Img src={staticFile('brand/cukcuk-icon.svg')} style={{ width: 132, height: 132 }} />
        </div>
        <div
          style={{
            background: '#fff',
            padding: '8px 18px',
            borderRadius: 999,
            fontWeight: 800,
            fontSize: 22,
            color: C.blue2,
            boxShadow: '0 8px 24px rgba(0,0,0,.08)',
            whiteSpace: 'nowrap',
          }}
        >
          MISA CukCuk
        </div>
      </div>

      {/* khối chữ */}
      <div style={{ position: 'absolute', ...textBox, textAlign: vertical ? 'center' : 'left', opacity: titleIn, transform: `translateY(${(1 - titleIn) * 30}px)` }}>
        <div style={{ fontSize: 22, letterSpacing: 4, fontWeight: 800, color: C.green }}>BẢN ĐỒ TĂNG TRƯỞNG</div>
        <div
          style={{
            fontFamily: FONT.display,
            fontWeight: 700,
            fontSize: vertical ? 66 : 60,
            lineHeight: 1.2,
            whiteSpace: 'nowrap',
            marginTop: 20,
            color: C.deep,
          }}
        >
          Một đầu mối quản lý cho cả chuỗi
        </div>
        <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: vertical ? 'center' : 'flex-start', gap: 20, marginTop: vertical ? 34 : 40 }}>
          <div
            style={{
              fontFamily: FONT.display,
              fontWeight: 800,
              fontSize: vertical ? 220 : 240,
              lineHeight: 0.8,
              color: C.green,
              transform: `scale(${0.9 + 0.1 * bump})`,
              transformOrigin: vertical ? 'center bottom' : 'left bottom',
              minWidth: vertical ? 250 : 270,
            }}
          >
            {String(count).padStart(2, '0')}
          </div>
          <div style={{ paddingBottom: 14, textAlign: 'left' }}>
            <div style={{ fontFamily: FONT.display, fontSize: 46, fontWeight: 700, color: C.deep }}>chi nhánh</div>
            <div style={{ fontSize: 24, fontWeight: 500, color: '#4b5b55', marginTop: 4 }}>OM Nướng · TP.HCM</div>
          </div>
        </div>
        <div style={{ marginTop: 34, width: vertical ? '100%' : 560 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 22, fontWeight: 700, color: '#4b5b55' }}>
            <span>Bắt đầu: 4 chi nhánh</span>
            <span style={{ color: C.blue2 }}>2 năm cùng MISA CukCuk</span>
          </div>
          <div style={{ height: 12, borderRadius: 99, background: C.beige, marginTop: 12, overflow: 'hidden' }}>
            <div
              style={{
                height: '100%',
                width: `${years * 100}%`,
                borderRadius: 99,
                background: `linear-gradient(90deg, ${C.green}, ${C.blue})`,
              }}
            />
          </div>
        </div>
      </div>
      {/* mờ dần cuối clip về đúng nền khung đầu để vòng lặp nối liền */}
      <AbsoluteFill
        style={{
          background: C.paper,
          opacity: interpolate(frame, [durationInFrames - 26, durationInFrames - 2], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
        }}
      >
        <AbsoluteFill style={{ backgroundImage: `radial-gradient(${C.beige} 1.6px, transparent 1.6px)`, backgroundSize: '34px 34px', opacity: 0.7 }} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
