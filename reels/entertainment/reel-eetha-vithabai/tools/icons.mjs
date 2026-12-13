// tabler outline icons -> site/icons.js (inline svg strings, stroke=currentColor)
import { readFileSync, writeFileSync } from 'node:fs';
const names = ['home', 'ticket', 'movie', 'scale', 'heart', 'share-2', 'send-2', 'building-bank', 'music', 'microphone-2', 'flag', 'map-pin', 'quote', 'help', 'users', 'book', 'camera'];
const out = {};
for (const n of names) {
  try { const s = readFileSync(`../../../assets/icons/tabler/${n}.svg`, 'utf8'); const inner = s.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>[\s\S]*$/, '').replace(/<path stroke="none"[^>]*\/>/, ''); out[n] = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`; }
  catch (e) { console.error('missing', n); }
}
writeFileSync('site/icons.js', 'window.ICON=' + JSON.stringify(out) + ';');
console.log(Object.keys(out).join(' '));
