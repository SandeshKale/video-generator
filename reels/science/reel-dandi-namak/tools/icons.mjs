// tabler outline icons -> site/icons.js (inline svg strings, stroke=currentColor)
import { readFileSync, writeFileSync } from 'node:fs';
const names = ['heart','share-2','bell','x','ban','route','map-pin','sun','waves','hourglass','scale','receipt','users','walk','footprint','scroll','mail','calendar','check','wheat','sailboat','brand-youtube'];
const out = {};
for (const n of names) {
  try { const s = readFileSync(`../../../assets/icons/tabler/${n}.svg`, 'utf8'); const inner = s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>[\s\S]*$/, '').replace(/<path stroke="none"[^>]*\/>/, ''); out[n] = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`; }
  catch (e) { console.error('missing', n); }
}
writeFileSync('site/icons.js', 'window.ICON=' + JSON.stringify(out) + ';');
console.log(Object.keys(out).join(' '));
