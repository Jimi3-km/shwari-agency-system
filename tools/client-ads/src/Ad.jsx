import React from 'react';
import { AbsoluteFill, Audio, Img, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';

const F = '"Space Grotesk", Arial, sans-serif';

const useIn = (delay = 0) => { const f = useCurrentFrame(), { fps } = useVideoConfig(); return spring({ frame: f - delay, fps, config: { damping: 11 } }); };

// Each scene gets its own look; a slow camera drift means nothing is ever still.
const Scene = ({ bg, photo, len, children }) => {
  const f = useCurrentFrame(), k = f / len;
  return <AbsoluteFill style={{ background: bg, overflow: 'hidden' }}>
    {photo && <Img src={staticFile(photo)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.05 + k * 0.12})` }} />}
    {photo && <AbsoluteFill style={{ background: 'rgba(8,9,16,.58)' }} />}
    {[0, 1, 2].map(i => <div key={i} style={{ position: 'absolute', width: 520 + i * 200, height: 520 + i * 200, borderRadius: '50%', border: '3px solid rgba(255,255,255,.12)', left: (i % 2 ? -260 : 640) + Math.sin(f / 30 + i) * 50, top: 120 + i * 560 + Math.cos(f / 36 + i) * 50 }} />)}
    <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center', transform: `scale(${1 + k * 0.05})`, padding: 70 }}>{children}</AbsoluteFill>
  </AbsoluteFill>;
};

const Word = ({ text, delay, size, color }) => {
  const s = useIn(delay);
  return <span style={{ display: 'inline-block', margin: '0 14px', fontFamily: F, fontWeight: 700, fontSize: size, color, transform: `translateY(${(1 - s) * 90}px) scale(${0.6 + s * 0.4})`, opacity: Math.min(1, s * 1.5) }}>{text}</span>;
};
const Slam = ({ text, size, color = '#fff', step = 4 }) => <div style={{ textAlign: 'center', lineHeight: 1.08 }}>{text.split(' ').map((w, i) => <Word key={i} text={w} delay={i * step} size={size} color={color} />)}</div>;

const Card = ({ n, text, accent }) => {
  const s = useIn(), t = useIn(8), line = useIn(14);
  return <div style={{ textAlign: 'center' }}>
    <div style={{ fontFamily: F, fontWeight: 700, fontSize: 360, lineHeight: 1, color: 'rgba(255,255,255,.22)', transform: `scale(${s}) rotate(${(1 - s) * -20}deg)` }}>{n}</div>
    <div style={{ marginTop: 20, background: '#fff', borderRadius: 44, padding: '56px 50px', width: 900, fontFamily: F, fontWeight: 700, fontSize: 84, lineHeight: 1.1, color: '#12131C', transform: `translateY(${(1 - t) * 200}px)`, opacity: t }}>{text}</div>
    <div style={{ margin: '30px auto 0', height: 16, borderRadius: 8, background: accent, width: 700 * line }} />
  </div>;
};

const Cta = ({ cta, contact, accent }) => {
  const f = useCurrentFrame(), s = useIn(16);
  return <div style={{ textAlign: 'center' }}>
    <Slam text={cta} size={118} />
    <div style={{ marginTop: 70, display: 'inline-block', background: '#fff', color: accent, borderRadius: 90, padding: '40px 70px', fontFamily: F, fontWeight: 700, fontSize: 66, transform: `scale(${s * (1 + Math.sin(f / 5) * 0.03)})` }}>{contact}</div>
    <div style={{ marginTop: 40, fontSize: 110, color: '#fff', transform: `translateY(${Math.sin(f / 6) * 18}px)` }}>↑</div>
  </div>;
};

// Three or four words at a time, the spoken one lit.
const Captions = ({ words, accent }) => {
  const f = useCurrentFrame(), { fps } = useVideoConfig(), t = f / fps;
  if (!words.length || t > words[words.length - 1].e + 0.4) return null;
  let i = 0; while (i + 1 < words.length && words[i + 1].s <= t) i++;
  const page = words.slice(i - (i % 3), i - (i % 3) + 3);
  return <div style={{ position: 'absolute', bottom: 250, width: '100%', textAlign: 'center' }}>
    <span style={{ background: 'rgba(0,0,0,.62)', borderRadius: 26, padding: '18px 30px', fontFamily: F, fontWeight: 700, fontSize: 56 }}>
      {page.map((w, j) => <span key={j} style={{ color: w === words[i] ? '#FFE45C' : '#fff', margin: '0 8px' }}>{w.w}</span>)}
    </span>
  </div>;
};

export const Ad = ({ business, accent, hook, points, cta, contact, photos, words, duration, voice }) => {
  const [handle] = React.useState(() => delayRender('font'));
  React.useEffect(() => {
    new FontFace('Space Grotesk', `url(${staticFile('_font.woff2')})`, { weight: '700' }).load()
      .then(f => document.fonts.add(f)).catch(e => console.warn('font', e)).finally(() => continueRender(handle));
  }, [handle]);
  const { fps } = useVideoConfig(), total = Math.round(duration * fps);
  const hookLen = Math.round(total * 0.2), ctaLen = Math.round(total * 0.28), each = Math.floor((total - hookLen - ctaLen) / points.length);
  const looks = [accent, '#12131C', '#0F5C53', '#3B2A8C', '#8A2E4B'];
  const scenes = [{ len: hookLen, el: <Slam text={hook} size={140} /> },
    ...points.map((p, i) => ({ len: each, el: <Card n={i + 1} text={p} accent={accent} /> })),
    { len: total - hookLen - each * points.length, el: <Cta cta={cta} contact={contact} accent={accent} /> }];
  let at = 0;
  return <AbsoluteFill style={{ background: '#0B0C14' }}>
    {scenes.map((s, i) => { const from = at; at += s.len; return <Sequence key={i} from={from} durationInFrames={s.len}>
      <Scene bg={looks[i % looks.length]} photo={photos[i % (photos.length || 1)]} len={s.len}>{s.el}</Scene>
      <Audio src={staticFile(i ? '_whoosh.wav' : '_pop.wav')} volume={0.45} />
    </Sequence>; })}
    <div style={{ position: 'absolute', top: 110, width: '100%', textAlign: 'center', fontFamily: F, fontWeight: 700, fontSize: 46, letterSpacing: 3, color: '#fff' }}>{business.toUpperCase()}</div>
    <Captions words={words} accent={accent} />
    <div style={{ position: 'absolute', bottom: 0, height: 16, background: '#fff', width: `${interpolate(useCurrentFrame(), [0, total], [0, 100])}%` }} />
    <Audio src={staticFile('_music.wav')} volume={voice ? 0.14 : 0.5} loop />
    {voice && <Sequence from={Math.round(0.3 * fps)}><Audio src={staticFile('vo.mp3')} volume={1} /></Sequence>}
  </AbsoluteFill>;
};
