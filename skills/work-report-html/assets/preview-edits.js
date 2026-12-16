/* Inline in report previews only. This does not send edits over the network. */
(() => {
  const revision = document.documentElement.dataset.reportRevision;
  const nodes = [...document.querySelectorAll('[data-report-edit]')];
  const open = document.querySelector('[data-open-edits]');
  const reset = document.querySelector('[data-reset-edits]');
  const save = document.querySelector('[data-export-edits]');
  const status = document.querySelector('[data-edit-status]');
  const say = value => { if (status) status.textContent = value; };
  if (!revision || !open || !save || !nodes.length) return;
  const entries = nodes.map(node => ({ node, id: node.dataset.reportEdit, before: node.textContent, input: null }));
  if (new Set(entries.map(e => e.id)).size !== entries.length ||
      entries.some(e => !/^[a-z][a-z0-9_-]{0,79}$/.test(e.id))) {
    open.disabled = save.disabled = true;
    say('编辑字段无效。请在对话中告诉助手需要修改的文字。');
    return;
  }
  open.onclick = () => {
    for (const entry of entries) {
      if (entry.input) continue;
      const label = document.createElement('label');
      const input = document.createElement('textarea');
      label.textContent = '编辑：' + (entry.node.dataset.reportLabel || entry.id);
      input.value = entry.before;
      input.rows = 3;
      label.append(input);
      entry.node.insertAdjacentElement('afterend', label);
      entry.input = input;
      input.oninput = () => {
        entry.node.textContent = input.value;
        say('有本地修改，请下载修改清单并上传到原对话。');
      };
    }
    entries[0].input.focus();
  };
  if (reset) reset.onclick = () => {
    for (const entry of entries) {
      if (entry.input) entry.input.value = entry.before;
      entry.node.textContent = entry.before;
    }
    say('已恢复当前草稿的原始文字。');
  };
  save.onclick = () => {
    const edits = entries.flatMap(({id,before,input}) => input && input.value !== before ?
      [{id,before,after:input.value}] : []);
    if (!edits.length) { say('没有可导出的修改。'); return; }
    const patch = {schema:'work-report-html/preview-edits-v1',revision,edits};
    const url = URL.createObjectURL(new Blob([JSON.stringify(patch,null,2)],{type:'application/json'}));
    const a = document.createElement('a');
    a.href = url;
    a.download = '汇报修改-' + revision.replace(/[^a-z0-9_-]/gi,'-').slice(0,80) + '.json';
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
    say('已下载修改清单。请上传到原对话，由助手应用后再确认。');
  };
})();
