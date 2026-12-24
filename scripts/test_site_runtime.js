// Exercise the site's actual event handlers with small fixtures. No browser or npm required.
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('index.html', 'utf8');
const site = fs.readFileSync('assets/site.js', 'utf8');
const inline = Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g), m => m[1]);
const bootstrap = inline.find(s => s.includes('window.$docsify.plugins'));
const config = inline.find(s => s.includes('window.$docsify ='));

function element() {
  const el = new EventTarget();
  el.children = [];
  el.append = (...items) => el.children.push(...items);
  el.appendChild = child => el.append(child);
  el.classList = new Set();
  el.classList.remove = el.classList.delete;
  return el;
}

const location = {hash: '#/ig-0478/paper-1-review'};
const document = element();
document.body = element();
document.createElement = element;
const window = Object.assign(element(), {location, matchMedia: () => ({matches: true, addEventListener() {}})});
const context = vm.createContext({window, document, location, innerWidth: 320, URLSearchParams});
vm.runInContext(config, context);

// The inline fallback must also remove the search plugin, whose index contains answers.
window.$docsify.plugins.push(() => {});
vm.runInContext(bootstrap, context);
assert.equal(window.$docsify.plugins.length, 1);
let filter;
const route = {path: '/ig-0478/'};
window.$docsify.plugins[0]({afterEach: f => { filter = f; }}, {route});
assert.equal(filter('hub'), 'hub');
for (const path of ['/ig-0478/chapter-1', '/as-9618/paper-2-review-2', '/a2-9618/paper-4-review']) {
  route.path = path;
  const rendered = filter('private solution');
  assert.ok(rendered.includes('role="alert"') && !rendered.includes('private solution'), 'missing script fallback');
}

// Expose private callbacks only in the in-memory test copy of the IIFE.
vm.runInContext(site.replace(/\}\)\(\);\s*$/,
  'window.test = {foldAnswers, preparePracticePrinting, selectSearchResult, focusSearchResult}; })();'), context);
const api = window.test;
const cache = new Map();
context.localStorage = {
  getItem: key => cache.get(key) ?? null,
  setItem: (key, value) => cache.set(key, value),
  removeItem: key => cache.delete(key)
};
const search = window.$docsify.search;
const key = 'docsify.search.index/' + search.namespace;
const expiry = 'docsify.search.expires/' + search.namespace;
const valid = Object.fromEntries(search.paths.concat('/').map(path => {
  const slug = '#' + path + '?id=test';
  return [path, {[slug]: {slug, title: 'Test', body: 'Text'}}];
}));
cache.set(key, JSON.stringify(valid));
cache.set(expiry, String(Date.now() + 60000));
assert.ok(window.csChecklistPlugin.prepareSearchCache(search));
assert.equal(cache.get(key), JSON.stringify(valid), 'reuse valid index');
for (const broken of ['{', 'null', '{}', '[]', JSON.stringify({...valid, '/old': null})]) {
  cache.set(key, broken);
  cache.set(expiry, String(Date.now() + 60000));
  cache.set('unrelated', 'keep');
  assert.ok(window.csChecklistPlugin.prepareSearchCache(search));
  assert.ok(!cache.has(key) && !cache.has(expiry), 'broken index must be rebuilt');
  assert.equal(cache.get('unrelated'), 'keep');
}
context.localStorage.setItem = () => { throw new Error('storage denied'); };
assert.equal(window.csChecklistPlugin.prepareSearchCache(search), false, 'unavailable search must be explicit');

const body = {textContent: 'private solution'};
const heading = Object.assign(element(), {
  textContent: 'Indicative Marking Points', tagName: 'H2', closest: () => null,
  nextSibling: body, nextElementSibling: body
});
let details;
heading.parentNode = {insertBefore: node => { details = node; }};
api.foldAnswers({querySelectorAll: () => [heading]});
assert.ok(details && !details.open && details.children.includes(body), 'paper solution not folded');
assert.equal(details.children[0].textContent, heading.textContent, 'answer in closed caption');

const section = element();
const closed = {open: false};
section.querySelector = () => closed;
section.querySelectorAll = () => [closed];
let buttons;
api.preparePracticePrinting(section, {after: controls => { buttons = controls.children; }});
const prints = [];
window.print = () => {
  window.dispatchEvent(new Event('beforeprint'));
  prints.push([section.classList.has('print-with-answers'), closed.open]);
  window.dispatchEvent(new Event('afterprint'));
};
for (const index of [0, 1, 0]) buttons[index].dispatchEvent(new Event('click'));
assert.deepEqual(prints, [[false, false], [true, true], [false, false]], 'print state survives cancellation');

document.body.classList.add('close');
document.closest = selector => selector.includes('.markdown-section');
document.dispatchEvent(new Event('focusin'));
assert.ok(!document.body.classList.has('close'), 'drawer covers content at 320px');
const link = {hash: '#/a2-9618/chapter-18?id=destination'};
const target = {closest: () => true, matches: () => false, hasAttribute: () => true,
  scrollIntoView() {}, focus() { document.activeElement = this; }};
document.getElementById = id => id === 'destination' ? target : null;
document.querySelector = () => ({id: 'top'});
api.selectSearchResult({target: {closest: () => link}, button: 0});
location.hash = link.hash;
api.focusSearchResult();
assert.equal(document.activeElement, target, 'focus missed selected search result');
