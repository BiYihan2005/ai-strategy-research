// Relative URLs also work when GitHub Pages serves the site below a project path.
async function loadSnapshot(files, render) {
  const main = document.querySelector('main');
  main.setAttribute('aria-busy', 'true');
  const status = document.createElement('p');
  status.setAttribute('role', 'status');
  status.textContent = '正在读取数据…';
  main.prepend(status);
  try {
    const data = await Promise.all(files.map(async file => {
      const response = await fetch(`./data/${file}.json`);
      if (!response.ok) throw new Error(`${file}.json (HTTP ${response.status})`);
      return response.json();
    }));
    status.remove();
    render(...data);
  } catch (error) {
    console.error('读取快照失败', error);
    main.prepend(status);
    status.setAttribute('role', 'alert');
    status.textContent = location.protocol === 'file:'
      ? '请在仓库目录运行 python3 -m http.server 8000，再访问 http://localhost:8000/。'
      : '数据未能完整加载，请刷新重试或检查 data 目录中的 JSON 文件。';
  } finally {
    main.removeAttribute('aria-busy');
  }
}
