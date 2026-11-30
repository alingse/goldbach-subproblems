(() => {
  'use strict';
  const tasks = window.GOLDBACH_TASKS;
  const host = document.getElementById('task-index-app');
  if (!host || !Array.isArray(tasks)) return;

  const states = {delivered: '已交付', partial: '部分交付'};
  const evidenceTypes = [
    ['Lean 核验', /lean/i], ['纸笔推导', /纸笔|解析证明|数学证明|筛法推导/],
    ['程序或枚举', /程序|脚本|复算|穷举|枚举|计算证书|数值检验/],
    ['有限样本', /样本|算例|有限区间|有限实例|有限核对|数值例/]
  ];
  const ordered = [...tasks].sort((a,b) => Number(a.id)-Number(b.id));
  const subCodes = new Set(ordered.flatMap(task => (task.subtasks || []).map(sub => sub.code)));
  const delivered = ordered.filter(t => t.state === 'delivered').length;
  const partial = ordered.filter(t => t.state === 'partial').length;
  document.getElementById('task-totals').textContent = '全部 ' + ordered.length + ' 项 · 已交 ' + delivered + ' · 部分 ' + partial;

  function el(tag, cls, value) {
    const element = document.createElement(tag);
    if (cls) element.className = cls;
    if (value !== undefined) element.textContent = value;
    return element;
  }
  function link(text, url) {
    const a = el('a', '', text);
    a.href = url;
    return a;
  }
  function text(value) {
    return Array.isArray(value) ? value.join('、') : String(value || '');
  }
  function field(list, title, value) {
    if (!value) return;
    const description = el('dd');
    for (const part of text(value).split(/\b(\d+\.\d+)\b/)) {
      description.append(subCodes.has(part) ? link(part,'#task-'+part) : part);
    }
    list.append(el('dt','',title),description);
  }
  const form = el('form','ti-filters');
  form.setAttribute('role','search');
  function control(title, input) {
    const label = el('label','',title);
    label.append(input);
    form.append(label);
    return input;
  }
  function menu(title, opts) {
    const select = el('select');
    for (const [value,label] of opts) {
      const option = el('option','',label);
      option.value = value;
      select.append(option);
    }
    return control(title,select);
  }
  const query = control('编号或关键词',el('input'));
  query.type = 'search';
  query.placeholder = '例如 50.2、51.5、半素数';
  const state = menu('交付状态',[['','全部状态'],...Object.entries(states)]);
  const kinds = [...new Set(ordered.map(t=>t.kind).filter(Boolean))];
  const kind = menu('结论性质',[['','全部性质'],...kinds.map(value=>[value,value])]);
  const evidence = menu('证据类型',[['','全部证据'],...evidenceTypes.map(([label])=>[label,label])]);
  const reset = el('button','','重置筛选');
  reset.type = 'reset';
  form.append(reset);
  const counter = el('p','ti-count');
  counter.setAttribute('role','status');
  const results = el('div','ti-results');
  const shortcuts = el('nav','ti-links');
  shortcuts.setAttribute('aria-label','分项编号快捷入口');
  for (const task of ordered.filter(task => task.subtasks?.length)) {
    const group = el('span','ti-links');
    group.append(el('strong','','第 '+task.id+' 项'));
    for (const sub of task.subtasks) {
      const shortcut = link(sub.code,'#task-'+sub.code);
      shortcut.title = sub.title;
      shortcut.setAttribute('aria-label',sub.code+' '+sub.title);
      group.append(shortcut);
    }
    shortcuts.append(group);
  }
  host.replaceChildren(form,shortcuts,counter,results);

  const indexed = new Map();
  const nodeSources = new Map((window.GOLDBACH_TREE?.branches || [])
    .flatMap(branch => branch.nodes.map(node => [node.id, node.links || []])));
  const rowList = [];
  function linksFor(code,data) {
    const group = el('div','ti-links');
    group.append(link('本项链接','#task-'+code));
    if (data.node) group.append(link('查看命题树节点','#proof-'+data.node));
    const direct = data.links || [];
    const sources = direct.length ? direct : (nodeSources.get(data.node) || []).slice(0,2);
    for (const [label,url] of sources) {
      if (url) group.append(link(direct.length ? label : '支线资料 · ' + label,url));
    }
    return group;
  }
  function makeRow(task) {
    const id = String(task.id);
    const row = el('details','ti-row');
    row.id = 'task-'+id;
    indexed.set(id,row);
    const summary = el('summary','ti-summary');
    summary.append(el('span','ti-id','#'+id),el('span','ti-title',task.title),
      el('span','ti-state ti-'+task.state,states[task.state]),el('span','ti-kind',task.kind));
    const body = el('div','ti-detail');
    const fields = el('dl','ti-fields');
    field(fields,'已得结果',task.result);
    field(fields,'缺口与后续',task.next);
    field(fields,'证据与范围',task.evidence);
    body.append(fields,linksFor(id,task));
    if (task.subtasks?.length) {
      body.append(el('h3','','本项细分'));
      const group = el('div','ti-subtasks');
      for (const sub of task.subtasks) {
        const child = el('details','ti-sub');
        child.id = 'task-'+sub.code;
        indexed.set(String(sub.code),child);
        const head = el('summary');
        const sublink = link(sub.code,'#task-'+sub.code);
        sublink.className='ti-sub-id';
        head.append(sublink,el('b','',sub.title));
        if (sub.state) head.append(el('small','ti-substate',sub.state));
        const details = el('dl','ti-fields');
        field(details,'研究者',sub.owner);
        field(details,'已得结果',sub.result);
        field(details,'缺口与后续',sub.next);
        field(details,'证据与范围',sub.evidence);
        child.append(head,details,linksFor(sub.code,sub));
        group.append(child);
      }
      body.append(group);
    }
    row.append(summary,body);
    return row;
  }
  for (const task of ordered) {
    const row=makeRow(task);
    rowList.push([task,row]);
    results.append(row);
  }
  const empty = el('p','ti-empty','没有匹配的原编号。可更换关键词或重置筛选。');
  results.append(empty);

  function termsFor(task) {
    const terms = [task.title,task.result,task.next,text(task.evidence),task.branch,task.kind];
    for (const sub of task.subtasks || []) terms.push(sub.code,sub.title,sub.owner,sub.state,sub.result,sub.next,sub.evidence);
    return terms.join(' ').toLowerCase();
  }
  function selectedCode(q) {
    const match = /^(?:#?(?:task-)?|第\s*)(\d+(?:\.\d+)?)(?:\s*项)?$/.exec(q);
    return match?.[1] || '';
  }
  function redraw() {
    const q = query.value.trim().toLowerCase();
    const code = selectedCode(q);
    const evidenceMatch = evidenceTypes.find(([label])=>label===evidence.value)?.[1];
    let shown = 0;
    for (const [task,row] of rowList) {
      const codeMatches = String(task.id)===code || (task.subtasks || []).some(sub=>String(sub.code)===code);
      const matches = (!state.value || state.value===task.state) && (!kind.value || kind.value===task.kind) &&
        (!evidenceMatch || evidenceMatch.test([task.evidence,...(task.subtasks || []).map(sub=>sub.evidence)].join(' '))) &&
        (!q || (code ? codeMatches : termsFor(task).includes(q)));
      row.hidden = !matches;
      if (matches) {
        shown += 1;
        if (code.includes('.')) {
          row.open=true;
          indexed.get(code).open=true;
        }
      }
    }
    counter.textContent='显示 '+shown+' / '+ordered.length+' 个原编号';
    empty.hidden=shown>0;
  }

  function showLinkedRow() {
    const match=/^#task-(\d+(?:\.\d+)?)$/.exec(location.hash);
    const item=match && indexed.get(match[1]);
    if (!item) return;
    const parent=indexed.get(match[1].split('.')[0]);
    if (parent.hidden) {
      for (const input of [query,state,kind,evidence]) input.value='';
      redraw();
    }
    parent.open=true;
    item.open=true;
    item.firstElementChild.focus({preventScroll:true});
    item.scrollIntoView({block:'start'});
  }
  form.addEventListener('input',redraw);
  form.addEventListener('change',redraw);
  form.addEventListener('reset',()=>requestAnimationFrame(redraw));
  form.addEventListener('submit',event=>{event.preventDefault();redraw();});
  window.addEventListener('hashchange', () => requestAnimationFrame(showLinkedRow));
  host.addEventListener('click', event => {
    const chosen=event.target.closest('a[href^="#task-"]');
    if (chosen && chosen.hash===location.hash) requestAnimationFrame(showLinkedRow);
  });
  redraw();
  if (location.hash.startsWith('#task-')) requestAnimationFrame(showLinkedRow);
})();
