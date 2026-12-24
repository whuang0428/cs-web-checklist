(function () {
  'use strict';

  var courseRoutes = {
    '/ig-0478/': { className: 'course-ig', label: 'IGCSE 0478' },
    '/as-9618/': { className: 'course-as', label: 'AS 9618' },
    '/a2-9618/': { className: 'course-a2', label: 'A Level 9618' }
  };

  function currentCourse(path) {
    var route = Object.keys(courseRoutes).find(function (prefix) {
      return path.indexOf(prefix) === 0;
    });
    return route ? { prefix: route, data: courseRoutes[route] } : null;
  }

  function applyCourseIdentity(path) {
    document.body.classList.remove('course-ig', 'course-as', 'course-a2');
    var course = currentCourse(path);
    if (course) {
      document.body.classList.add(course.data.className);
    }
  }

  function prepareMain() {
    var main = document.querySelector('main');
    if (main) {
      main.id = 'main-content';
      main.tabIndex = -1;
    }
  }

  function prepareSkipLink() {
    if (document.documentElement.dataset.skipLinkReady) return;
    document.documentElement.dataset.skipLinkReady = 'true';

    var focusMain = function (event) {
      var link = event.target.closest && event.target.closest('.skip-link');
      if (!link) return;
      // Docsify hides main on the cover. On course pages main also contains
      // the menu and sidebar, so skip straight to the article instead.
      var main = document.querySelector('.cover.show .cover-course-action') ||
        document.querySelector('article.markdown-section');
      if (!main) return;
      event.preventDefault();
      event.stopImmediatePropagation();
      if (main.tagName === 'ARTICLE') {
        main.tabIndex = -1;
        if (narrowScreen.matches) document.body.classList.remove('close');
      }
      main.scrollIntoView({ block: 'start' });
      window.setTimeout(function () { main.focus(); }, 0);
    };

    document.addEventListener('click', focusMain, true);
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Enter') focusMain(event);
    }, true);
  }

  function isAnswerHeading(heading) {
    var text = heading.textContent.trim().toLowerCase();
    return text.indexOf('quick check answers') !== -1 ||
      text.indexOf('indicative marking points') !== -1 ||
      text.indexOf('practice mark scheme') !== -1 ||
      text.endsWith(' drill answers') ||
      text === 'file-operation check answers' ||
      text === 'mark scheme' || text.endsWith(' mark scheme') ||
      text.indexOf('model answers') !== -1;
  }

  // Drill answers may contain extra headings. Only the next teaching unit
  // ends the disclosure, even when a worked example is inserted by mistake.
  function endsDrill(heading, next) {
    var title = next.textContent.trim();
    return title.endsWith(' Drill') ||
      ['Required Ideas and Exam Language', 'Key exam terms', 'Java Testing Workshop',
        'Stepwise Refinement', 'Maintainable Programs', 'Efficient Pseudocode'].includes(title) ||
      (heading.textContent.trim() === 'Addressing Transfer Drill Answers' &&
        title === 'Worked Example 1 — Addressing and Memory Trace');
  }

  // Use the same section boundaries as the Markdown checker. An unexpected
  // heading (including a Setext heading) may still be part of the solution.
  function endsAnswer(heading, next) {
    var title = next.textContent.trim();
    var current = heading.textContent.trim();
    // The search index preserves heading order and titles but omits levels.
    if (!next.tagName || next.tagName === 'H2') {
      if (current === 'Quick Check Answers') return title === '20-Mark Exam Practice';
      if (['Final Revision Checklist', 'Topic Review Checklist', 'Final Check', 'Result Review'].includes(title)) return true;
    }
    var question = current.match(/^Question (\d+)\b/);
    var following = title.match(/^Question (\d+)\b/);
    if (question && following && (!next.tagName || next.tagName === 'H3')) {
      return Number(following[1]) === Number(question[1]) + 1;
    }
    return (current.startsWith('Serial transmission') && title.startsWith('Parallel transmission')) ||
      (current.startsWith('Parallel transmission') && title.startsWith('2.1.5 '));
  }

  // Only the label and possible mark allocation belong in a closed disclosure.
  function answerCaption(heading) {
    var text = heading.textContent.trim();
    var label = text.match(/^(?:(?:Question \d+ |(?:20 Marks )?Practice |(?:Serial|Parallel) transmission — )?Indicative Marking Points|Quick Check Answers|File-operation check answers|[a-z /-]+? drill answers)(?: \[\d+\])?/i);
    return label ? label[0] : 'Answers';
  }

  function foldAnswers(section) {
    Array.from(section.querySelectorAll('h2, h3, h4')).forEach(function (heading) {
      if (!isAnswerHeading(heading) || heading.closest('details')) return;

      // Drill solutions run to the next H2. A stray H3/H4 must not expose the
      // rest of a solution in the reading view or a student's printout.
      var drill = /(?: drill|file-operation check) answers$/i.test(heading.textContent.trim());
      var level = drill ? 2 : headingLevel(heading);
      var details = document.createElement('details');
      details.className = 'answer-disclosure';
      var summary = document.createElement('summary');
      summary.textContent = answerCaption(heading);
      details.appendChild(summary);

      // Docsify can wrap a stand-alone legacy span in a paragraph.
      var previous = heading.previousElementSibling;
      var alias = '.legacy-anchor[id*="mark-scheme"]';
      if (previous && (previous.matches(alias) || previous.querySelector(alias)) &&
          !previous.textContent.trim()) {
        details.appendChild(previous);
      }
      heading.classList.add('answer-heading');
      heading.parentNode.insertBefore(details, heading);
      var node = heading;
      while (node) {
        if (node !== heading && node.nodeType === 1) {
          if (node.matches('.docsify-pagination-container')) break;
          if (node.matches('h1, h2, h3, h4, h5, h6') && headingLevel(node) <= level &&
              (drill ? endsDrill(heading, node) : endsAnswer(heading, node))) break;
        }
        var next = node.nextSibling;
        details.appendChild(node);
        node = next;
      }
    });
  }

  function preparePracticePrinting(section, contents) {
    if (!section.querySelector('.answer-disclosure')) return;
    var controls = document.createElement('div');
    controls.className = 'practice-print';
    var student = document.createElement('button');
    student.type = 'button';
    student.textContent = 'Print without answers';
    student.addEventListener('click', function () { window.print(); });

    var answers = document.createElement('button');
    answers.type = 'button';
    answers.textContent = 'Print with answers';
    answers.addEventListener('click', function () {
      // Only this print job may reveal answers. Preserve the reader's open sections.
      function includeAnswers() {
        var closed = section.querySelectorAll('.answer-disclosure:not([open])');
        section.classList.add('print-with-answers');
        closed.forEach(function (item) { item.open = true; });
        window.addEventListener('afterprint', function () {
          section.classList.remove('print-with-answers');
          closed.forEach(function (item) { item.open = false; });
        }, { once: true });
      }
      window.addEventListener('beforeprint', includeAnswers, { once: true });
      try {
        window.print();
      } finally {
        window.removeEventListener('beforeprint', includeAnswers);
      }
    });
    controls.append(student, answers);
    contents.after(controls);
  }

  function headingLevel(heading) {
    return Number(heading.tagName.substring(1));
  }

  function revealContentAnchor(id, focus) {
    var target = document.getElementById(id);
    if (!target || !target.closest('.markdown-section')) return;
    var parent = target.parentElement;
    while (parent) {
      if (parent.tagName === 'DETAILS') parent.open = true;
      parent = parent.parentElement;
    }
    // Grouped solutions retain their own question headings inside the disclosure.
    if (target.matches('.legacy-anchor') && target.closest('.answer-disclosure')) {
      var marker = target.parentElement.tagName === 'P' ? target.parentElement : target;
      target = marker.nextElementSibling || target;
    }
    var destination = target.matches('.answer-heading') ?
      target.closest('.answer-disclosure').querySelector('summary') : target;
    destination.scrollIntoView({ block: 'start' });
    if (focus) {
      if (!destination.hasAttribute('tabindex') && destination.tagName !== 'SUMMARY') {
        destination.tabIndex = -1;
      }
      destination.focus({ preventScroll: true });
    }
  }

  var pendingSearch = '';
  var narrowScreen = window.matchMedia('(max-width: 768px)');

  // Tab and Shift+Tab can leave the drawer without activating a link.
  document.addEventListener('focusin', function (event) {
    if (narrowScreen.matches && event.target.closest('.markdown-section, .skip-link')) {
      document.body.classList.remove('close');
    }
  });

  narrowScreen.addEventListener('change', function () {
    // Reset the theme's inverted drawer state when switching layouts.
    document.body.classList.remove('close');
    var menu = document.querySelector('.sidebar-toggle');
    if (menu && narrowScreen.matches && document.activeElement.closest('.sidebar')) {
      menu.focus({ preventScroll: true });
    }
  });

  function focusSearchResult() {
    if (!pendingSearch || pendingSearch !== window.location.hash) return;
    var id = new URLSearchParams(pendingSearch.split('?')[1]).get('id');
    pendingSearch = '';
    if (id && document.getElementById(id)) {
      revealContentAnchor(id, true);
    } else {
      document.getElementById('main-content').focus({ preventScroll: true });
    }
  }

  function selectSearchResult(event) {
    var link = event.target.closest('a[href^="#/"]');
    if (!link || event.button !== 0 ||
        event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    // Move focus on both layouts, but only dismiss the mobile drawer.
    if (narrowScreen.matches) document.body.classList.remove('close');
    pendingSearch = link.hash;
    if (pendingSearch.split('?')[0] === window.location.hash.split('?')[0]) {
      // Selecting the same heading again need not trigger a route change.
      window.setTimeout(focusSearchResult, 0);
    }
  }

  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape' || !narrowScreen.matches || event.defaultPrevented) return;
    var menu = document.querySelector('.sidebar-toggle');
    if (!menu || !event.target.closest('.sidebar, .markdown-section, #main-content')) return;
    document.body.classList.remove('close');
    menu.focus({ preventScroll: true });
  });

  // A delayed layout correction must not reopen an answer the reader closed.
  var anchorTimer, adjustedDisclosure;
  document.addEventListener('click', function (event) {
    var summary = event.target.closest('.answer-disclosure > summary');
    if (summary) {
      adjustedDisclosure = summary.parentElement;
      window.clearTimeout(anchorTimer);
    }
  }, true);

  function restoreContentAnchor(hash) {
    if (hash !== window.location.hash) return;
    window.clearTimeout(anchorTimer);
    var query = hash.split('?')[1];
    var id = query && new URLSearchParams(query).get('id');
    var target = id && document.getElementById(id);
    if (!target || (adjustedDisclosure && adjustedDisclosure.contains(target))) return;
    revealContentAnchor(id, false);
    anchorTimer = window.setTimeout(function () {
      if (hash === window.location.hash) revealContentAnchor(id, false);
    }, 700);
  }

  function preparePageContents(path) {
    if (!/\/(?:chapter-\d+|paper-\d-review(?:-2)?)(?:\.md)?$/.test(path)) return;
    var section = document.querySelector('.markdown-section');
    if (!section || section.querySelector('.page-contents')) return;
    var omitted = ['Official Syllabus Checklist', 'Core Knowledge',
      'Required Ideas and Exam Language', 'Worked Examples'];
    var headings = Array.from(section.querySelectorAll('h2[id]')).filter(function (heading) {
      return omitted.indexOf(heading.textContent.trim()) === -1;
    });
    if (!headings.length) return;

    var details = document.createElement('details');
    details.className = 'page-contents';
    var summary = document.createElement('summary');
    summary.textContent = 'On this page · ' + headings.length + ' sections';
    details.appendChild(summary);
    var nav = document.createElement('nav');
    nav.setAttribute('aria-label', 'On this page');
    var list = document.createElement('ul');
    headings.forEach(function (heading) {
      var item = document.createElement('li');
      var link = document.createElement('a');
      link.textContent = isAnswerHeading(heading) ? answerCaption(heading) :
        heading.closest('.answer-disclosure') ? 'Answer section' : heading.textContent.trim();
      link.href = window.location.hash.split('?')[0] + '?id=' + encodeURIComponent(heading.id);
      link.addEventListener('click', function () {
        window.setTimeout(function () { revealContentAnchor(heading.id, true); }, 0);
      });
      item.appendChild(link);
      list.appendChild(item);
    });
    nav.appendChild(list);
    details.appendChild(nav);
    var metadata = section.querySelector('.chapter-meta');
    var title = section.querySelector('h1');
    var preceding = metadata || title;
    if (preceding) {
      preceding.after(details);
      preparePracticePrinting(section, details);
    }
  }

  window.addEventListener('hashchange', function (event) {
    window.clearTimeout(anchorTimer);
    adjustedDisclosure = null;
    // Cross-page links wait for doneEach, which owns the new article.
    if (event.oldURL.split('?id=')[0] === event.newURL.split('?id=')[0]) {
      window.setTimeout(restoreContentAnchor, 0, window.location.hash);
    }
  });

  function isOverviewHeading(heading) {
    var text = heading.textContent.trim();
    return text.endsWith('Chapter at a Glance') || text.endsWith('Threats at a Glance');
  }

  function prepareChapterOverviews() {
    var content = document.querySelector('.markdown-section');
    if (!content) return;

    Array.from(content.querySelectorAll('h2, h3')).forEach(function (heading) {
      if (!isOverviewHeading(heading) || heading.dataset.overviewReady) return;

      var level = headingLevel(heading);
      var topicSelector = 'H' + (level + 1);
      var nodes = [];
      var node = heading.nextSibling;

      while (node) {
        if (node.nodeType === 1 && node.matches('hr')) break;
        if (node.nodeType === 1 && /^H[1-6]$/.test(node.tagName) && headingLevel(node) <= level) break;
        nodes.push(node);
        node = node.nextSibling;
      }

      if (!nodes.length) return;

      var overview = document.createElement('section');
      overview.className = 'chapter-overview';
      if (heading.id) overview.setAttribute('aria-labelledby', heading.id);
      heading.parentNode.insertBefore(overview, nodes[0]);
      nodes.forEach(function (item) { overview.appendChild(item); });

      var topics = Array.from(overview.children).filter(function (child) {
        return child.tagName === topicSelector;
      });

      topics.forEach(function (topicHeading, index) {
        var nextTopic = topics[index + 1] || null;
        var topic = document.createElement('article');
        topic.className = 'overview-topic';
        overview.insertBefore(topic, topicHeading);

        var topicNode = topicHeading;
        while (topicNode && topicNode !== nextTopic) {
          var next = topicNode.nextSibling;
          topic.appendChild(topicNode);
          topicNode = next;
        }

        Array.from(topic.querySelectorAll('p')).forEach(function (paragraph) {
          if (paragraph.querySelector('[lang="zh-CN"]')) {
            paragraph.classList.add('overview-cn-hint');
          }
          var strong = paragraph.querySelector(':scope > strong:first-child');
          if (strong && strong.textContent.trim() === 'Exam cue:') {
            paragraph.classList.add('overview-exam-cue');
          }
        });
      });

      var intro = Array.from(overview.children).find(function (child) {
        return child.tagName === 'P';
      });
      if (intro) intro.classList.add('overview-intro');
      heading.dataset.overviewReady = 'true';
    });
  }

  function prepareTables() {
    document.querySelectorAll('.markdown-section table').forEach(function (table, index) {
      if (table.parentElement.classList.contains('table-scroll')) return;

      var wrapper = document.createElement('div');
      wrapper.className = 'table-scroll';
      wrapper.tabIndex = 0;
      wrapper.setAttribute('role', 'region');
      wrapper.setAttribute('aria-label', 'Scrollable data table ' + (index + 1));
      table.parentNode.insertBefore(wrapper, table);
      wrapper.appendChild(table);

      var updateOverflow = function () {
        wrapper.classList.toggle('has-overflow', wrapper.scrollWidth > wrapper.clientWidth + 1);
      };
      updateOverflow();
      window.addEventListener('resize', updateOverflow, { passive: true });
    });
  }

  var mermaidObserver = null;
  var mermaidResizeReady = false;
  var mermaidSettleTimer = null;
  var mermaidFinalSettleTimer = null;

  function diagramHeading(container) {
    var node = container.previousElementSibling;
    while (node && !node.matches('h1, h2, h3, h4')) {
      node = node.previousElementSibling;
    }
    return node ? node.textContent.trim() : '';
  }

  function tightenMermaidSvg(svg) {
    if (!svg.matches('.flowchart, .statediagram, .erDiagram')) return;

    var root = svg.querySelector('g.root');
    var viewBox = svg.viewBox && svg.viewBox.baseVal;
    if (!root || !viewBox || viewBox.width <= 0 || viewBox.height <= 0) return;

    var bounds;
    try {
      bounds = root.getBBox();
    } catch (error) {
      return;
    }
    if (bounds.width <= 0 || bounds.height <= 0) return;

    var contentRatio = (bounds.width * bounds.height) / (viewBox.width * viewBox.height);
    var excessWidth = viewBox.width - bounds.width;
    var excessHeight = viewBox.height - bounds.height;
    if (contentRatio >= 0.3 || (excessWidth <= 64 && excessHeight <= 64)) return;

    var padding = 16;
    var width = bounds.width + padding * 2;
    var height = bounds.height + padding * 2;
    svg.setAttribute('viewBox', [
      bounds.x - padding,
      bounds.y - padding,
      width,
      height
    ].join(' '));
    svg.setAttribute('width', width);
    svg.setAttribute('height', height);
    svg.style.removeProperty('max-width');
  }

  function updateMermaidOverflow() {
    document.querySelectorAll('.markdown-section .mermaid').forEach(function (container, index) {
      var hasOverflow = container.scrollWidth > container.clientWidth + 1;
      container.classList.toggle('has-overflow', hasOverflow);

      if (hasOverflow) {
        var heading = diagramHeading(container);
        container.tabIndex = 0;
        container.setAttribute('role', 'region');
        container.setAttribute(
          'aria-label',
          heading ? 'Scrollable diagram: ' + heading : 'Scrollable diagram ' + (index + 1)
        );
        container.dataset.mermaidA11y = 'true';
      } else if (container.dataset.mermaidA11y) {
        container.removeAttribute('tabindex');
        container.removeAttribute('role');
        container.removeAttribute('aria-label');
        delete container.dataset.mermaidA11y;
      }
    });
  }

  function settleMermaidDiagrams() {
    document.querySelectorAll('.markdown-section .mermaid svg').forEach(tightenMermaidSvg);
    updateMermaidOverflow();
  }

  function scheduleMermaidSettle() {
    window.clearTimeout(mermaidSettleTimer);
    window.clearTimeout(mermaidFinalSettleTimer);
    mermaidSettleTimer = window.setTimeout(function () {
      var settle = function () {
        window.requestAnimationFrame(function () {
          window.requestAnimationFrame(function () {
            settleMermaidDiagrams();
            mermaidFinalSettleTimer = window.setTimeout(settleMermaidDiagrams, 160);
          });
        });
      };

      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(settle, settle);
      } else {
        settle();
      }
    }, 0);
  }

  function prepareMermaidDiagrams() {
    var content = document.querySelector('.markdown-section');
    if (!content) return;

    if (mermaidObserver) mermaidObserver.disconnect();
    mermaidObserver = new MutationObserver(function (mutations) {
      var hasNewDiagram = mutations.some(function (mutation) {
        return Array.from(mutation.addedNodes).some(function (node) {
          return node.nodeType === 1 && (
            node.matches('.mermaid svg') ||
            (node.querySelector && node.querySelector('.mermaid svg'))
          );
        });
      });
      if (hasNewDiagram) scheduleMermaidSettle();
    });
    mermaidObserver.observe(content, { childList: true, subtree: true });

    if (!mermaidResizeReady) {
      window.addEventListener('resize', scheduleMermaidSettle, { passive: true });
      mermaidResizeReady = true;
    }
    scheduleMermaidSettle();
  }

  function constrainPagination(path) {
    var course = currentCourse(path);
    if (!course) return;

    var pagination = document.querySelector('.docsify-pagination-container');
    if (!pagination) return;

    pagination.querySelectorAll('a').forEach(function (link) {
      var href = link.getAttribute('href') || '';
      var normalized = href.replace(/^#/, '');
      if (normalized && normalized.indexOf(course.prefix) !== 0) {
        link.remove();
      }
    });

    if (!pagination.querySelector('.course-hub-return')) {
      var returnLink = document.createElement('a');
      returnLink.className = 'course-hub-return';
      returnLink.href = '#' + course.prefix;
      returnLink.textContent = 'Return to ' + course.data.label + ' hub';
      pagination.appendChild(returnLink);
    }
  }

  // Docsify parses the cached value even when expired, and writes the expiry
  // before the index. Treat an incomplete pair as a cache miss.
  function prepareSearchCache(search) {
    var key = 'docsify.search.index/' + search.namespace;
    var expires = 'docsify.search.expires/' + search.namespace;
    try {
      var index;
      try {
        index = JSON.parse(localStorage.getItem(key));
      } catch (error) {
        if (!(error instanceof SyntaxError)) throw error;
      }
      var paths = search.paths.concat('/');
      if (Number(localStorage.getItem(expires)) > Date.now() && index &&
          Object.keys(index).length === paths.length && paths.every(function (path) {
            var page = index[path];
            return page && Object.keys(page).length && Object.keys(page).every(function (slug) {
              var entry = page[slug];
              return entry && entry.slug === slug && typeof entry.title === 'string' &&
                typeof entry.body === 'string';
            });
          })) return true;

      localStorage.removeItem(expires);
      localStorage.removeItem(key);
      // Retire only this site's previous index to leave room for the new one.
      localStorage.removeItem('docsify.search.index/cs-revision-r6');
      localStorage.removeItem('docsify.search.expires/cs-revision-r6');
      localStorage.setItem(expires, '0');
      localStorage.removeItem(expires);
      return true;
    } catch (error) {
      return false;
    }
  }

  // Docsify 4 indexes each heading separately. Recover the answer boundaries
  // once, so a stray unlabelled subheading on another page cannot show a hint.
  var indexedAnswers;
  function inIndexedAnswer(href) {
    if (!indexedAnswers) {
      var index;
      try {
        index = JSON.parse(localStorage.getItem('docsify.search.index/' + window.$docsify.search.namespace));
      } catch (error) {
        return true;
      }
      // Until the boundaries are known, an excerpt could be a solution.
      if (!index) return true;
      indexedAnswers = new Set();
      Object.values(index).forEach(function (page) {
        var start;
        Object.values(page).forEach(function (entry) {
          var heading = { textContent: entry.title || '' };
          if (isAnswerHeading(heading)) {
            start = heading;
          } else if (start) {
            var drill = /(?: drill|file-operation check) answers$/i.test(start.textContent);
            if (drill ? endsDrill(start, heading) : endsAnswer(start, heading)) {
              start = null;
            } else {
              indexedAnswers.add(entry.slug);
            }
          }
        });
      });
    }
    return indexedAnswers.has(href);
  }

  function decorateSearchResults() {
    document.querySelectorAll('.matching-post').forEach(function (result) {
      var link = result.querySelector('a');
      var href = link ? link.getAttribute('href') || '' : '';
      // Docsify 4 also indexes the root README when paths omits it. Only
      // the cover is rendered there, so its README anchors cannot receive focus.
      if (href.split('?')[0] === '#/') {
        var panel = result.parentElement;
        result.remove();
        if (!panel.children.length) {
          var empty = document.createElement('p');
          empty.className = 'empty';
          empty.textContent = window.$docsify.search.noData;
          panel.appendChild(empty);
        }
        return;
      }
      if (result.querySelector('.search-course-label')) return;
      var title = link && link.querySelector('h2');
      // The label and live DOM are also available while indexing is in progress.
      var answer = title && isAnswerHeading(title);
      var id = new URLSearchParams(href.split('?')[1]).get('id');
      var current = href.split('?')[0] === window.location.hash.split('?')[0];
      var target = current && id && document.getElementById(id);
      var subpart = (title && /^Answer \([a-z]\)/i.test(title.textContent.trim())) ||
        (target ? target.closest('.answer-disclosure') : inIndexedAnswer(href));
      if (answer) title.textContent = answerCaption(title);
      if (title && subpart && !answer) {
        // A search hit's heading can itself contain the solution.
        var part = title.textContent.trim().match(/^Answer \([a-z]\)/i);
        var chapter = href.match(/\/chapter-(\d+)/);
        title.textContent = (chapter ? 'Chapter ' + chapter[1] + ' · ' : '') +
          (part ? part[0] : 'Answer');
      }
      result.querySelectorAll('p').forEach(function (excerpt) {
        if (answer || subpart) {
          excerpt.textContent = answer ? 'Open to view answers' : 'Open to view this part';
          return;
        }

        var rawText = excerpt.textContent || '';
        // A heading-only question can pick up the following legacy anchor
        // as its body. The heading always contains the actual prompt.
        var prompt = title && title.textContent.trim().match(/^(\([a-z]\))\s+(.+)/i);
        if (prompt) {
          title.textContent = 'Exam practice ' + prompt[1];
          rawText = prompt[2];
        }
        var hasLeadingEllipsis = /^\s*(?:\.\.\.|…)/.test(rawText);
        var hasTrailingEllipsis = /(?:\.\.\.|…)\s*$/.test(rawText);
        var fragments = rawText
          // Keep pseudocode placeholders such as <VariableName> intact.
          .replace(/<\/?(?:span|strong|small|div|a|br|img|li)\b[^>]*>/gi, ' ')
          .replace(/\*{2,3}|__|`/g, '')
          .replace(/^\s*[-+]\s+/gm, '')
          .split(/(?:\.\.\.|…)+/)
          .map(function (fragment) {
            // Search windows can cut through either end of an HTML tag.
            return fragment
              .replace(/^\s*[^<>]*(?:\b(?:id|class|lang|href|aria-hidden)=["']|chapter-meta|legacy-anchor|zh-CN["'])[^<>]*>?/i, '')
              .replace(/<(?:\/|span\b|strong\b|small\b|div\b|a\s|img\b)[^>]*$/i, '')
              .replace(/<(?:s|sp|spa|st|str|stro|stron|d|di)\s*$/i, '')
              .replace(/^\s*(?:[^<>" ]*">|\/?[a-z][a-z0-9-]*>|[gl]?t;)\s*/i, '')
              .replace(/^[\s+*.-]+|[\s+*.-]+$/g, '')
              .replace(/\s+/g, ' ')
              .trim();
          })
          .filter(Boolean);
        var uniqueFragments = [];

        fragments.forEach(function (fragment) {
          var key = fragment.toLowerCase();
          var duplicate = uniqueFragments.some(function (existing, index) {
            var existingKey = existing.toLowerCase();
            if (existingKey === key || (key.length > 15 && existingKey.indexOf(key) !== -1)) {
              return true;
            }
            if (existingKey.length > 15 && key.indexOf(existingKey) !== -1) {
              uniqueFragments[index] = fragment;
              return true;
            }
            return false;
          });
          if (!duplicate) uniqueFragments.push(fragment);
        });

        var cleanedText = uniqueFragments.slice(0, 3).join(' … ');
        if (hasLeadingEllipsis && cleanedText) cleanedText = '… ' + cleanedText;
        if (hasTrailingEllipsis && cleanedText) cleanedText += ' …';
        excerpt.textContent = cleanedText;
      });

      var identity = href.indexOf('/ig-0478/') !== -1 ? 'IGCSE 0478' :
        href.indexOf('/as-9618/') !== -1 ? 'AS 9618' :
        href.indexOf('/a2-9618/') !== -1 ? 'A Level 9618 · A2' : 'Shared resource';
      var label = document.createElement('span');
      label.className = 'search-course-label';
      label.textContent = identity;
      result.insertBefore(label, result.firstChild);
    });
  }

  function prepareSearch() {
    var input = document.querySelector('.search input');
    if (!input) {
      var sidebar = document.querySelector('.sidebar');
      if (sidebar && !sidebar.querySelector('.search-unavailable')) {
        var message = document.createElement('p');
        message.className = 'search-unavailable';
        message.setAttribute('role', 'status');
        message.textContent = 'Search unavailable. Check site storage and reload, or choose a page below and use Find in page.';
        sidebar.prepend(message);
      }
      return;
    }
    if (input.dataset.courseIdentityReady) return;
    input.dataset.courseIdentityReady = 'true';
    var panel = document.querySelector('.results-panel');
    if (panel && !panel.dataset.courseIdentityReady) {
      panel.dataset.courseIdentityReady = 'true';
      panel.addEventListener('click', selectSearchResult, true);
      new MutationObserver(decorateSearchResults).observe(panel, {
        childList: true,
        subtree: true
      });
    }
    input.addEventListener('input', function () {
      window.setTimeout(decorateSearchResults, 80);
    });
  }

  window.csChecklistPlugin = function (hook, vm) {
    // Docsify inserts the HTML before fetching the sidebar. Group solutions
    // in an inert fragment so even a print during that fetch is a student copy.
    hook.afterEach(function (html) {
      try {
        var template = document.createElement('template');
        template.innerHTML = html;
        foldAnswers(template.content);
        return template.innerHTML;
      } catch (error) {
        // A thrown hook would otherwise let Docsify use the original HTML.
        console.error('Could not prepare revision content', error);
        return '<p role="alert">This page could not be prepared. Reload to try again.</p>';
      }
    });
    hook.doneEach(function () {
      var hash = window.location.hash;
      window.setTimeout(function () {
        var path = vm.route.path || '/';
        prepareMain();
        prepareSkipLink();
        applyCourseIdentity(path);
        prepareChapterOverviews();
        preparePageContents(path);
        prepareTables();
        prepareMermaidDiagrams();
        constrainPagination(path);
        prepareSearch();
        focusSearchResult();
        restoreContentAnchor(hash);
      }, 0);
    });
  };
  window.csChecklistPlugin.prepareSearchCache = prepareSearchCache;
})();
