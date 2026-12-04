import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';
import { marked } from 'marked';
import { parse as parseYaml } from 'yaml';

const file = process.argv[2];
if (!file || process.argv.length !== 3) {
  console.error('使い方: node check.mjs pages.html または manga.md');
  process.exit(1);
}

const source = readFileSync(file, 'utf8');
const markdown = /\.m(?:d|arkdown)$/i.test(file);
const dom = new JSDOM(markdown ? '' : source);
const { window } = dom;
Object.assign(globalThis, {
  window, document: window.document, DOMParser: window.DOMParser,
  Element: window.Element, Option: window.Option,
});
const { default: mermaid } = await import('mermaid');
mermaid.initialize({ startOnLoad: false, look: 'handDrawn' });

const blocks = [];
if (markdown) {
  marked.walkTokens(marked.lexer(source), token => {
    if (token.type === 'code' && token.lang === 'mermaid') blocks.push(token.text);
  });
} else {
  for (const script of document.querySelectorAll('script[type="text/mermaid"]')) {
    blocks.push(script.textContent.trim());
  }
}

if (blocks.length === 0) {
  console.error('Mermaid のコマが見つからない');
  process.exitCode = 1;
}
for (const [index, block] of blocks.entries()) {
  try {
    if (markdown) {
      const header = /^---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(block);
      if (!header || parseYaml(header[1])?.config?.look !== 'handDrawn') {
        throw new Error('front matter に look: handDrawn が必要');
      }
    }
    const { config, diagramType } = await mermaid.parse(block);
    if (config.look !== undefined && config.look !== 'handDrawn') {
      throw new Error('look に handDrawn 以外が指定されている');
    }
    console.log(`コマ ${index + 1}: OK (${diagramType})`);
  } catch (error) {
    console.error(`コマ ${index + 1}: ${error.message ?? error}`);
    process.exitCode = 1;
  }
}
