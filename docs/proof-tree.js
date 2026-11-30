(() => {
  'use strict';

  function mountTree() {
    const host = document.getElementById('proof-tree-app');
    const tree = window.GOLDBACH_TREE;
    if (!host || !tree || !tree.root || !tree.branches) return;

    const statusLabels = {
      open: '待证明', partial: '部分完成', proved: '已证明',
      conditional: '条件结论', closed: '已结项'
    };
    const all = new Map([[tree.root.id, tree.root]]);
    const children = new Map();
    const parentOf = new Map();
    const branchOf = new Map();
    const refs = new Map();
    const uses = tree.uses || [];
    const collapsed = new Set();
    let filtered = false;

    for (const branch of tree.branches) {
      for (const node of branch.nodes) {
        all.set(node.id, node);
        branchOf.set(node.id, branch);
        const parent = node.parent || branch.id;
        parentOf.set(node.id, parent);
        if (!children.has(parent)) children.set(parent, []);
        children.get(parent).push(node);
      }
    }
    for (const node of all.values()) {
      for (const target of node.refs || []) {
        if (!all.has(target) || target === node.id) continue;
        for (const [from, to] of [[node.id, target], [target, node.id]]) {
          if (!refs.has(from)) refs.set(from, new Set());
          refs.get(from).add(to);
        }
      }
    }

    function el(tag, className, content) {
      const node = document.createElement(tag);
      if (className) node.className = className;
      if (content !== undefined) node.textContent = content;
      return node;
    }
    function button(className, label) {
      const node = el('button', className, label);
      node.type = 'button';
      return node;
    }
    function status(node) {
      return el('span', 'pt-status pt-' + node.status, statusLabels[node.status]);
    }
    function isPending(node) {
      return node.status === 'open' || node.status === 'partial';
    }
    const intro = el('p', 'pt-intro', '树线表示问题与子问题。点开命题，可查看它采用的结果、供哪些下游使用，以及还缺什么条件。');
    const toolbar = el('div', 'pt-toolbar');
    const modes = el('div', 'pt-modes');
    modes.setAttribute('role', 'group');
    modes.setAttribute('aria-label', '筛选命题');
    const showAll = button('pt-mode', '全部命题');
    const showPending = button('pt-mode', '尚未完成');
    const count = el('span', 'pt-counter');
    count.setAttribute('role', 'status');
    const jumpLabel = el('label', 'pt-jump', '跳到分支');
    const jump = el('select');
    jumpLabel.append(jump);
    jump.addEventListener('change', () => {
      const lane = document.getElementById(jump.value);
      if (!lane) return;
      lane.open = true;
      lane.querySelector('summary').focus({preventScroll: true});
      lane.scrollIntoView({block: 'start'});
      jump.selectedIndex = 0;
    });
    modes.append(showAll, showPending);
    toolbar.append(modes, count, jumpLabel);
    const rootBox = el('div', 'pt-origin');
    const lanes = el('div', 'pt-lanes');
    const dialog = el('dialog', 'pt-dialog');
    dialog.setAttribute('aria-labelledby', 'pt-node-title');
    host.replaceChildren(intro, toolbar, rootBox, lanes, dialog);

    function nodeHash(node) {
      return '#proof-' + encodeURIComponent(node.id);
    }
    function linkedNode() {
      if (!location.hash.startsWith('#proof-') || location.hash === '#proof-tree') return;
      try {
        return all.get(decodeURIComponent(location.hash.slice(7)));
      } catch {
        return undefined;
      }
    }
    function visit(node) {
      if (location.hash !== nodeHash(node)) {
        // A direct link lacks an in-page origin to return to on dismissal.
        const previousSteps = linkedNode() ? history.state?.proofTreeSteps : 0;
        const steps = Number.isInteger(previousSteps) ? previousSteps + 1 : null;
        history.pushState({...history.state, proofTreeSteps: steps}, '', nodeHash(node));
      }
      syncLocation();
    }
    function dismiss() {
      const selected = linkedNode();
      if (dialog.open) dialog.close();
      if (!selected) return;
      const steps = history.state?.proofTreeSteps;
      if (steps > 0) {
        history.go(-steps);
      } else {
        history.replaceState({...history.state, proofTreeSteps: 0}, '', '#proof-tree');
      }
      document.getElementById('proof-' + selected.id)?.focus({preventScroll: true});
    }

    function nodeButton(node, isRoot = false) {
      const choice = button(isRoot ? 'pt-node pt-root' : 'pt-node');
      choice.dataset.node = node.id;
      choice.id = 'proof-' + node.id;
      choice.setAttribute('aria-haspopup', 'dialog');
      const meta = el('span', 'pt-node-meta');
      const numbered = node.title.match(/^(第 [0-9、]+ 项|[0-9]+\.[0-9]+) · (.+)$/u);
      if (isRoot || numbered) meta.append(el('span', 'pt-address', isRoot ? '父命题' : numbered[1]));
      meta.append(status(node));
      if (filtered && !isRoot && !isPending(node)) {
        choice.classList.add('pt-context');
        meta.append(el('span', 'pt-context-label', '关联背景'));
      }
      choice.append(meta, el('span', 'pt-node-title', numbered ? numbered[2] : node.title));
      choice.addEventListener('click', () => visit(node));
      return choice;
    }
    rootBox.append(nodeButton(tree.root, true));

    function openNode(node) {
      const heading = el('h3', '', node.title);
      heading.id = 'pt-node-title';
      const close = button('pt-close', '关闭');
      close.addEventListener('click', dismiss);
      const bar = el('div', 'pt-dialog-bar');
      const permalink = el('a', 'pt-permalink', '此命题链接');
      permalink.href = nodeHash(node);
      bar.append(status(node), permalink, close);
      const parent = all.get(parentOf.get(node.id));
      const breadcrumb = el('div', 'pt-breadcrumb');
      if (branchOf.has(node.id)) breadcrumb.append(el('span', '', branchOf.get(node.id).title));
      if (parent) {
        const up = button('pt-parent', parent.title);
        up.addEventListener('click', () => visit(parent));
        breadcrumb.append(el('span', 'pt-breadcrumb-sep', '›'), up);
      }
      const fields = el('dl', 'pt-fields');
      for (const [label, value] of [['研究者', node.owner], ['命题范围', node.detail],
        ['用在哪里', node.use], ['证明边界', node.gap]]) {
        if (value) fields.append(el('dt', '', label), el('dd', '', value));
      }
      const taskLinks = el('dd', 'pt-sources');
      function taskLink(code) {
        const a = el('a', '', '第 ' + code + ' 项');
        a.href = '#task-' + code;
        taskLinks.append(a);
      }
      for (const task of window.GOLDBACH_TASKS || []) {
        if (task.node === node.id) taskLink(task.id);
        for (const sub of task.subtasks || []) {
          if (sub.node === node.id) taskLink(sub.code);
        }
      }
      if (taskLinks.childElementCount) fields.append(el('dt', '', '原编号目录'), taskLinks);
      const directional = new Set();
      for (const [label, from, to] of [['本命题采用', 1, 0], ['用于下游', 0, 1]]) {
        const group = el('dd', 'pt-connections');
        for (const edge of uses) {
          if (edge[from] !== node.id) continue;
          const target = all.get(edge[to]);
          if (!target) continue;
          directional.add(target.id);
          const link = button('pt-connection');
          link.append(el('strong', '', target.title), el('span', '', edge[2]));
          link.addEventListener('click', () => visit(target));
          group.append(link);
        }
        if (group.childElementCount) fields.append(el('dt', '', label), group);
      }
      const related = el('dd', 'pt-related');
      for (const id of refs.get(node.id) || []) {
        if (directional.has(id)) continue;
        const next = all.get(id);
        const link = button('pt-ref', next.title);
        link.addEventListener('click', () => visit(next));
        related.append(link);
      }
      if (related.childElementCount) fields.append(el('dt', '', '相关命题'), related);
      if (node.links && node.links.length) {
        const sources = el('dd', 'pt-sources');
        for (const [label, url] of node.links) {
          const link = el('a', '', label);
          link.href = url;
          sources.append(link);
        }
        fields.append(el('dt', '', '查阅来源'), sources);
      }
      dialog.replaceChildren(bar, breadcrumb, heading, fields);
      if (!dialog.open) dialog.showModal();
      close.focus({preventScroll: true});
      dialog.scrollTop = 0;
    }
    function syncLocation() {
      const node = linkedNode();
      if (!node) {
        if (dialog.open) dialog.close();
        return;
      }
      const id = 'proof-' + node.id;
      if (filtered && !document.getElementById(id)) {
        filtered = false;
        draw();
      }
      const choice = document.getElementById(id);
      const lane = choice.closest('.pt-lane');
      if (lane) lane.open = true;
      if (!dialog.open) {
        choice.scrollIntoView({block: 'nearest'});
        choice.focus({preventScroll: true});
      }
      openNode(node);
    }
    dialog.addEventListener('cancel', event => {
      event.preventDefault();
      dismiss();
    });
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const box = dialog.getBoundingClientRect();
      if (event.clientX < box.left || event.clientX > box.right ||
          event.clientY < box.top || event.clientY > box.bottom) dismiss();
    });

    function retainedNodes() {
      if (!filtered) return new Set(all.keys());
      const keep = new Set();
      for (const node of all.values()) {
        if (node === tree.root || !isPending(node)) continue;
        keep.add(node.id);
        for (const id of refs.get(node.id) || []) keep.add(id);
        for (const [source, target] of uses) {
          if (source === node.id) keep.add(target);
          if (target === node.id) keep.add(source);
        }
        for (const child of children.get(node.id) || []) keep.add(child.id);
      }
      for (let id of [...keep]) {
        while (parentOf.has(id)) {
          id = parentOf.get(id);
          keep.add(id);
        }
      }
      return keep;
    }
    function nodeList(parent, keep) {
      const list = el('ul', 'pt-children');
      for (const node of children.get(parent) || []) {
        if (!keep.has(node.id)) continue;
        const item = el('li', 'pt-item');
        item.append(nodeButton(node));
        if (children.has(node.id)) {
          const sub = nodeList(node.id, keep);
          if (sub.childElementCount) item.append(sub);
        }
        list.append(item);
      }
      return list;
    }
    function draw() {
      const keep = retainedNodes();
      const groups = [];
      let shown = 0;
      let pending = 0;
      const placeholder = el('option', '', '选择分支');
      placeholder.value = '';
      jump.replaceChildren(placeholder);
      tree.branches.forEach((branch, index) => {
        const shownNodes = branch.nodes.filter(node => keep.has(node.id)).length;
        if (!shownNodes) return;
        shown += shownNodes;
        pending += branch.nodes.filter(isPending).length;
        const lane = el('details', 'pt-lane');
        lane.id = 'pt-branch-' + branch.id;
        const option = el('option', '', branch.title);
        option.value = lane.id;
        jump.append(option);
        lane.open = !collapsed.has(branch.id);
        const summary = el('summary', 'pt-branch');
        summary.append(el('span', 'pt-branch-index', '分支 ' + (index + 1)), el('strong', '', branch.title));
        lane.append(summary);
        if (branch.detail) lane.append(el('p', 'pt-branch-info', branch.detail));
        lane.append(nodeList(branch.id, keep));
        lane.addEventListener('toggle', () => {
          if (!lane.isConnected) return;
          if (lane.open) collapsed.delete(branch.id);
          else collapsed.add(branch.id);
        });
        groups.push(lane);
      });
      lanes.replaceChildren(...groups);
      lanes.style.setProperty('--pt-columns', String(groups.length || 1));
      showAll.setAttribute('aria-pressed', String(!filtered));
      showPending.setAttribute('aria-pressed', String(filtered));
      count.textContent = filtered
        ? '图中待证明或部分完成 ' + pending + ' 个节点，另列关联背景 ' + (shown - pending) + ' 个'
        : '图中 ' + shown + ' 个子节点，待证明或部分完成 ' + pending + ' 个';
    }
    showAll.addEventListener('click', () => { filtered = false; draw(); });
    showPending.addEventListener('click', () => { filtered = true; draw(); });
    draw();
    window.addEventListener('hashchange', syncLocation);
    syncLocation();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mountTree, {once: true});
  else mountTree();
})();
