// Makes dist-single/index.html: the built game as ONE html file (JavaScript and CSS inside),
// for places that need a single file, such as a claude.ai artifact. Run: npm run build:single
import fs from 'node:fs';
import path from 'node:path';
const dist = 'dist', out = 'dist-single';
let html = fs.readFileSync(path.join(dist, 'index.html'), 'utf8');
html = html.replace(/<link rel="stylesheet"[^>]*href="(\/assets\/[^"]+\.css)"[^>]*>/g, (m, f) =>
  '<style>' + fs.readFileSync(path.join(dist, f), 'utf8') + '</style>');
html = html.replace(/<script type="module"[^>]*src="(\/assets\/[^"]+\.js)"[^>]*><\/script>/g, (m, f) => {
  const js = fs.readFileSync(path.join(dist, f), 'utf8');
  if (/<\/script/i.test(js)) throw new Error('script end tag inside ' + f);
  return '<script type="module">' + js + '</script>';
});
html = html.replace(/<link rel="modulepreload"[^>]*>/g, '');
if (/\/assets\//.test(html)) throw new Error('a file was not inlined');
fs.mkdirSync(out, {recursive: true});
fs.writeFileSync(path.join(out, 'index.html'), html);
console.log('wrote', path.join(out, 'index.html'), (html.length / 1024).toFixed(0) + ' KB');
