// Execute the summarizer shipped with the extension on the saved Readability text.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { stripTypeScriptTypes } from 'node:module';

const read = path => readFileSync(new URL(path, import.meta.url), 'utf8');
const source = read('../frontend/src/bookmarkProcessor.ts');
const start = source.indexOf('function splitSentences(');
const stop = source.indexOf('export class BookmarkProcessor');
assert.ok(start !== -1 && stop > start);
const code = stripTypeScriptTypes(source.slice(start, stop));
const summarize = new Function('text', code + '\nreturn smartSummary(text, "", 1000);');
const hash = text => createHash('sha256').update(text).digest('hex');
for (const item of JSON.parse(read('web10/pages.json'))) {
  const text = read('web10/articles/' + String(item.id).padStart(2, '0') + '.txt');
  assert.equal(hash(text), item.article_sha256);
  assert.equal(summarize(text), item.summary, item.page_title);
}
const tutorial = JSON.parse(read('tutorial/expected.json'));
const text = read('tutorial/article.txt');
assert.equal(hash(text), tutorial.articleSha256);
assert.equal(summarize(text), tutorial.summary);
const diagnostic = code.replace('return summary.trim();', 'return { sorted, simMatrix };');
const result = new Function('text', diagnostic + '\nreturn smartSummary(text, "", 1000);')(text);
assert.equal(result.sorted.length, tutorial.sentenceCount);
assert.deepEqual(result.sorted.slice(0, 2).map(row => row.idx + 1), [65, 52]);
assert.equal(result.simMatrix[51][64], tutorial.pair.cosine);
assert.equal(result.sorted.slice(0, 8).map(row => row.s).join(' '), tutorial.summary);
assert.equal((tutorial.summary + ' ' + result.sorted[8].s).length, tutorial.lengthWithNext);
console.log('저장한 열 편의 요약이 모두 일치합니다. 파이썬 자습서는 294문장 중 8문장, 915자입니다.');
