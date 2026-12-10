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
import { TransitionSeries, linearTiming } from '@remotion/transitions';
import { fade } from '@remotion/transitions/fade';
import { slide } from '@remotion/transitions/slide';
import { wipe } from '@remotion/transitions/wipe';
import { C, FONT } from './theme';
import { ensureFonts } from './fonts';
import { Embers } from './Embers';

ensureFonts();

const ease = Easing.bezier(0.22, 1, 0.36, 1);

const Reveal: React.FC<{ delay?: number; children: React.ReactNode; y?: number }> = ({ delay = 0, children, y = 40 }) => {
  const frame = useCurrentFrame();
  const t = interpolate(frame - delay, [0, 22], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease });
  return (
    <div style={{ opacity: t, transform: `translateY(${(1 - t) * y}px)`, clipPath: `inset(0 0 ${(1 - t) * 100}% 0)` }}>
      {children}
    </div>
  );
};

// Cảnh ảnh thật + thẻ chữ màu kem
const PhotoScene: React.FC<{
  src: string;
  no: string;
  kicker: string;
  title: React.ReactNode;
  sub?: string;
  side?: 'left' | 'right';
  zoomFrom?: number;
  focus?: string;
}> = ({ src, no, kicker, title, sub, side = 'left', zoomFrom = 1.16, focus = '50% 50%' }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(frame, [0, durationInFrames], [zoomFrom, 1.02]);
  const panel = interpolate(frame, [6, 30], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease });
  return (
    <AbsoluteFill style={{ background: C.paper }}>
      <AbsoluteFill style={{ overflow: 'hidden' }}>
        <Img
          src={staticFile(src)}
          style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: focus, transform: `scale(${z})` }}
        />
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background:
            side === 'left'
              ? 'linear-gradient(90deg, rgba(11,40,30,.55) 0%, rgba(11,40,30,.15) 45%, transparent 70%)'
              : 'linear-gradient(270deg, rgba(11,40,30,.55) 0%, rgba(11,40,30,.15) 45%, transparent 70%)',
        }}
      />
      <div
        style={{
          position: 'absolute',
          bottom: 90,
          [side]: 90,
          width: 720,
          background: 'rgba(251,246,236,.96)',
          borderRadius: 36,
          padding: '44px 52px 48px',
          boxShadow: '0 30px 80px rgba(0,0,0,.25)',
          transform: `translateY(${(1 - panel) * 80}px)`,
          opacity: panel,
          fontFamily: FONT.body,
          color: C.ink,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <span style={{ fontFamily: FONT.display, fontWeight: 800, fontSize: 30, color: C.amber }}>{no}</span>
          <span style={{ height: 2, width: 60, background: C.amber }} />
          <span style={{ fontWeight: 800, fontSize: 21, letterSpacing: 3, color: C.green }}>{kicker}</span>
        </div>
        <Reveal delay={14}>
          <div style={{ fontFamily: FONT.display, fontWeight: 700, fontSize: 62, lineHeight: 1.14, color: C.deep, marginTop: 18 }}>
            {title}
          </div>
        </Reveal>
        {sub && (
          <Reveal delay={24} y={20}>
            <div style={{ fontSize: 26, lineHeight: 1.45, marginTop: 18, color: '#3d4b45', fontWeight: 500 }}>{sub}</div>
          </Reveal>
        )}
      </div>
    </AbsoluteFill>
  );
};

const Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const l = spring({ frame: frame - 8, fps, config: { damping: 14 } });
  const r = spring({ frame: frame - 16, fps, config: { damping: 14 } });
  const x = spring({ frame: frame - 30, fps, config: { damping: 8, stiffness: 200 } });
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 60%, #fff 0%, ${C.paper} 45%, ${C.cream} 100%)` }}>
      <Embers seed="intro" count={50} />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', flexDirection: 'column', fontFamily: FONT.body }}>
        <Reveal delay={0} y={20}>
          <div style={{ fontWeight: 800, fontSize: 24, letterSpacing: 8, color: C.green }}>CASE STUDY · NGÀNH NHÀ HÀNG – ẨM THỰC</div>
        </Reveal>
        <div style={{ display: 'flex', alignItems: 'center', gap: 56, marginTop: 56 }}>
          <Img
            src={staticFile('brand/om-logo-green.svg')}
            style={{ height: 150, transform: `translateX(${(1 - l) * -260}px)`, opacity: l }}
          />
          <div style={{ fontFamily: FONT.display, fontSize: 110, color: C.amber, fontWeight: 300, transform: `scale(${x}) rotate(${(1 - x) * 90}deg)` }}>
            ×
          </div>
          <Img
            src={staticFile('brand/misa-cukcuk.svg')}
            style={{ height: 96, transform: `translateX(${(1 - r) * 260}px)`, opacity: r }}
          />
        </div>
        <Reveal delay={44}>
          <div style={{ fontFamily: FONT.serif, fontStyle: 'italic', fontSize: 64, color: C.deep, marginTop: 64 }}>
            Lửa than giữ vị — dữ liệu giữ nhịp
          </div>
        </Reveal>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const BigNumber: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const n = Math.round(interpolate(frame, [20, 70], [4, 10], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) }));
  const z = interpolate(frame, [0, durationInFrames], [1.12, 1]);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ overflow: 'hidden' }}>
        <Img src={staticFile('photos/p19.webp')} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})` }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(8,40,30,.1) 20%, rgba(8,40,30,.78) 100%)' }} />
      <Embers seed="num" count={36} opacity={0.9} />
      <AbsoluteFill style={{ justifyContent: 'flex-end', padding: '0 110px 90px', fontFamily: FONT.body, color: '#fff' }}>
        <Reveal y={20}>
          <div style={{ fontWeight: 800, fontSize: 24, letterSpacing: 6, color: C.amber }}>02 · MỞ RỘNG CHUỖI</div>
        </Reveal>
        <div style={{ display: 'flex', alignItems: 'flex-end', gap: 40 }}>
          <div style={{ fontFamily: FONT.display, fontWeight: 800, fontSize: 300, lineHeight: 0.85, textShadow: '0 20px 60px rgba(0,0,0,.35)' }}>
            4<span style={{ color: C.amber, margin: '0 24px' }}>→</span>
            {String(n).padStart(2, '0')}
          </div>
          <div style={{ paddingBottom: 40 }}>
            <Reveal delay={30}>
              <div style={{ fontFamily: FONT.display, fontSize: 64, fontWeight: 700 }}>chi nhánh</div>
            </Reveal>
            <Reveal delay={40} y={16}>
              <div style={{ fontSize: 30, fontWeight: 500, opacity: 0.92 }}>trong 2 năm · hơn 1.000 lượt khách mỗi ngày cao điểm</div>
            </Reveal>
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - 6, fps, config: { damping: 15 } });
  return (
    <AbsoluteFill style={{ background: C.paper, fontFamily: FONT.body }}>
      <AbsoluteFill style={{ overflow: 'hidden', opacity: 0.18 }}>
        <Img src={staticFile('photos/p26.webp')} style={{ width: '100%', height: '100%', objectFit: 'cover', filter: 'grayscale(1)' }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, ${C.paper}F0 30%, ${C.paper}AA 100%)` }} />
      <Embers seed="out" count={40} />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', flexDirection: 'column', textAlign: 'center' }}>
        <div style={{ display: 'flex', gap: 80, alignItems: 'center', transform: `scale(${0.9 + 0.1 * s})`, opacity: s }}>
          {[
            ['02', 'năm đồng hành'],
            ['02', 'lần gia hạn'],
            ['01', 'đầu mối quản lý'],
          ].map(([a, b], i) => (
            <Reveal key={i} delay={8 + i * 8}>
              <div>
                <div style={{ fontFamily: FONT.display, fontWeight: 800, fontSize: 150, color: i === 2 ? C.blue2 : C.green, lineHeight: 1 }}>{a}</div>
                <div style={{ fontSize: 30, fontWeight: 700, color: C.deep }}>{b}</div>
              </div>
            </Reveal>
          ))}
        </div>
        <Reveal delay={40}>
          <div style={{ fontFamily: FONT.serif, fontStyle: 'italic', fontSize: 58, color: C.deep, marginTop: 70, maxWidth: 1400 }}>
            Vận hành hiệu quả, phát triển bền vững
          </div>
        </Reveal>
        <Reveal delay={54} y={16}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 36, marginTop: 50 }}>
            <Img src={staticFile('brand/om-logo-green.svg')} style={{ height: 70 }} />
            <span style={{ fontFamily: FONT.display, fontSize: 56, color: C.amber }}>×</span>
            <Img src={staticFile('brand/misa-cukcuk.svg')} style={{ height: 48 }} />
          </div>
        </Reveal>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const T = 18; // độ dài chuyển cảnh
export const STORY_SCENES = [120, 150, 150, 140, 140, 140, 150];
export const STORY_DURATION = STORY_SCENES.reduce((a, b) => a + b, 0) - T * (STORY_SCENES.length - 1);

export const StoryFilm: React.FC = () => (
  <AbsoluteFill style={{ background: C.paper }}>
    <TransitionSeries>
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[0]}>
        <Intro />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={wipe({ direction: 'from-left' })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[1]}>
        <PhotoScene
          src="photos/p26.webp"
          no="01"
          kicker="KHỞI ĐẦU"
          title="Từ một cơ sở trên đường Hoàng Văn Thụ"
          sub="OM Nướng định hình phong cách phục vụ riêng cho gia đình, dân văn phòng và những nhóm bạn sau giờ làm."
          focus="50% 40%"
        />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[2]}>
        <BigNumber />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={slide({ direction: 'from-right' })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[3]}>
        <PhotoScene
          src="photos/p07.webp"
          no="03"
          kicker="LỰA CHỌN"
          title="Một hệ thống quản lý tập trung"
          sub="MISA CukCuk theo dõi nhiều cơ sở trên một nền tảng, nắm tình hình toàn chuỗi."
          side="right"
          focus="30% 50%"
        />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={wipe({ direction: 'from-right' })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[4]}>
        <PhotoScene
          src="photos/p13.webp"
          no="04"
          kicker="KẾT NỐI"
          title={<>Gọi món QR · Hoá đơn · Kế toán MISA</>}
          sub="Dữ liệu bán hàng kết nối liên tục với nghiệp vụ hoá đơn và kế toán."
          side="right"
          focus="40% 50%"
        />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[5]}>
        <PhotoScene
          src="photos/p22.webp"
          no="05"
          kicker="ĐỒNG HÀNH"
          title="Sẵn sàng hỗ trợ, kể cả khi đêm đã muộn"
          sub="Chủ động cập nhật chính sách hoá đơn, thuế để nhà hàng an tâm vận hành."
          focus="50% 50%"
        />
      </TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={slide({ direction: 'from-bottom' })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence durationInFrames={STORY_SCENES[6]}>
        <Outro />
      </TransitionSeries.Sequence>
    </TransitionSeries>
  </AbsoluteFill>
);
