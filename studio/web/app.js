// 制作スタジオの画面。台帳（project.yaml・shots.yaml）を読んで表示する（開発の段取り STEP 1）。
// ビルドなし：Preact + htm をそのまま読み込む。ファイルを保存すると画面は自動で更新される。
import { html, render, useState, useEffect, useCallback } from './vendor/preact-htm.js';
import { AppMenu } from './appmenu.js';

const BASE_W = 1920;
const BASE_H = 1000;

// 開発の段取り。done: 動いているもの。
const PLAN = [
  [0, '作品フォルダと台帳', true],
  [1, '画面の骨組み', true],
  [2, '画面から直す', false],
  [3, '画像を埋める', false],
  [4, 'ツールを開くボタン', false],
  [5, '声と尺', false],
  [6, '効果音・環境音・BGM', false],
  [7, 'Vコン（音つき）', false],
  [8, '差し替え', false],
  [9, 'AIで素材', false],
  [10, '本番レンダー', false],
  [11, 'Resolveへ渡す', false],
  [12, '仕上げと公開', false],
  [13, 'ゲーム・Webサイトへ', false],
];

const TOOLS = [
  ['Cl', '#e8916f', 'Claude Code'], ['Cx', '#d5dae2', 'Codex CLI'], ['GP', '#74d3ae', 'ChatGPT'], ['VV', '#a8e08a', 'VOICEVOX'],
  ['Bl', '#f5a05a', 'Blender'], ['Un', '#c9cfd8', 'Unity'], ['Dr', '#8fb4ff', 'Resolve Studio'], ['', '#f5d06b', '作品フォルダ'],
];

const LIB_TABS = [['refs', '参考'], ['assets', '素材'], ['audio', '音']];

// ---- 画面に合わせて拡大・縮小（フルHD=1倍、4K=2倍）
function useFit() {
  const get = () => {
    const vw = window.innerWidth, vh = window.innerHeight;
    const z = Math.max(0.7, Math.min(3, Math.min(vw / BASE_W, vh / BASE_H)));
    return { z, w: Math.floor(vw / z), h: Math.floor(vh / z) };
  };
  const [fit, setFit] = useState(get);
  useEffect(() => {
    const on = () => setFit(get());
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
  }, []);
  return fit;
}

const stored = (k, d) => { try { return localStorage.getItem(k) ?? d; } catch (e) { return d; } };
const store = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* 保存できなくても動く */ } };
const fileUrl = (work, path) => '/files/' + encodeURIComponent(work) + '/' + path.split('/').map(encodeURIComponent).join('/');
const sec = (n) => (Math.round(n * 10) / 10).toFixed(1) + '秒';
const mmss = (n) => Math.floor(n / 60) + ':' + String(Math.round(n % 60)).padStart(2, '0');

function App() {
  const fit = useFit();
  const [works, setWorks] = useState([]);
  const [work, setWork] = useState(stored('studio.work', ''));
  const [data, setData] = useState(null);       // 最後に読めた台帳
  const [error, setError] = useState(null);     // 読めなかったときの内容
  const [loadedAt, setLoadedAt] = useState('');
  const [live, setLive] = useState(false);
  const [cutId, setCutId] = useState(stored('studio.cut', ''));
  const [lib, setLib] = useState('refs');

  const load = useCallback(async (name) => {
    try {
      const r = await fetch('/api/project?work=' + encodeURIComponent(name || ''));
      const j = await r.json();
      if (j.work && j.work !== name) setWork(j.work);
      if (j.ok) { setData(j.data); setError(null); setLoadedAt(j.loaded_at); }
      else setError(j.error);
    } catch (e) {
      setError({ text: 'サーバーにつながりません。デスクトップの「制作スタジオを開く」をもう一度押してください。' });
    }
  }, []);

  useEffect(() => {
    fetch('/api/works').then((r) => r.json()).then((j) => {
      setWorks(j.works);
      const name = j.works.includes(work) ? work : (j.works[0] || '');
      setWork(name);
      load(name);
    }).catch(() => setError({ text: 'サーバーにつながりません。' }));
  }, []);

  // 台帳や画面のファイルが変わったら、自動で読み直す
  useEffect(() => {
    if (!work) return undefined;
    store('studio.work', work);
    let boot = null;
    const es = new EventSource('/api/events?work=' + encodeURIComponent(work));
    es.addEventListener('hello', (e) => {
      const b = JSON.parse(e.data).boot;
      if (boot && b !== boot && !window.__studioBusy) location.reload(); // サーバーが新しくなった（更新のあと）
      boot = b;
      setLive(true);
      load(work);
    });
    es.addEventListener('web', () => { if (!window.__studioBusy) location.reload(); }); // 更新中はアプリ管理メニューが読み直す
    es.addEventListener('ledger', () => load(work));
    es.onerror = () => setLive(false);
    return () => es.close();
  }, [work]);

  const cuts = data ? data.cuts : [];
  const cut = cuts.find((c) => c.id === cutId) || cuts[0];
  useEffect(() => { if (cut) store('studio.cut', cut.id); }, [cut && cut.id]);

  const style = `width:${fit.w}px;height:${fit.h}px;zoom:${fit.z}`;
  if (!data) {
    return html`<div class="root" style=${style}>
      <header class="top"><p class="boot" style="flex:1 1 auto">${error ? error.text : '読み込み中…'}</p><${AppMenu} /></header></div>`;
  }
  const P = data.project;
  const now = P.stages.find((s) => s.status === 'now') || P.stages[0];
  const nowIndex = P.stages.indexOf(now);
  const imgCount = cuts.filter((c) => c.image).length;

  return html`
  <div class="root" style=${style}>
    <header class="top">
      <div class="logo"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.5v9l7-4.5z" fill="#fff"></path></svg></div>
      <div class="title">
        <small>制作スタジオ · ${P.kind} · ${P.style} · ${cuts.length}カット · ${mmss(data.total)}</small>
        <h1>${P.title}</h1>
      </div>
      <nav class="stages" aria-label="工程">
        ${P.stages.map((s, i) => html`
          <div class=${'stage' + (s === now ? ' on' : '')}>
            <span class="row" style="gap:6px"><span class=${'dot ' + s.status}>${s.status === 'done' ? '✓' : i + 1}</span><b>${s.name}</b></span>
            <span>${s.gate ? '◆ ' + s.gate : ''}</span>
          </div>`)}
      </nav>
      ${works.length > 1 && html`
        <select aria-label="作品" value=${work} onChange=${(e) => { setWork(e.target.value); load(e.target.value); }}
          style="min-height:38px;border-radius:9px;background:#1f2430;color:#e9edf3;border:1px solid #333a47;padding:0 8px">
          ${works.map((w) => html`<option value=${w}>${w}</option>`)}
        </select>`}
      <div class="live">
        <span><i class=${live ? '' : 'off'}></i>${live ? '台帳を見張っています' : 'サーバーにつながっていません'}</span>
        <span>読み込み ${loadedAt}</span>
      </div>
      <${AppMenu} />
    </header>

    <div class="nowbar">
      <section class="nowbox" aria-label="いまの工程">
        <div style="flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:3px">
          <span class="lab">${nowIndex + 1}. ${now ? now.name : ''} · 作業中</span>
          <span class="next">次にやること：${(now && now.next) || '（project.yaml の next に書く）'}</span>
          <span class="gate">完了の定義：${(now && now.done_when) || '—'} · <em>◆ 承認：${(now && now.gate) || '—'}</em></span>
        </div>
        <span class="soon">工程ごとのツールのボタン · STEP 4</span>
      </section>
      <section class=${'warnbox' + (data.warnings.length ? '' : ' clean')} aria-label="台帳のチェック">
        ${data.warnings.length
          ? html`<b>台帳の気になるところ · ${data.warnings.length}件</b><ul>${data.warnings.map((w) => html`<li>${w}</li>`)}</ul>`
          : html`<b style="color:#7fe3b4">台帳に問題はありません</b><span class="cap">承認待ちの一覧は STEP 9 から</span>`}
      </section>
    </div>

    <div class="cols">
      <${Library} work=${work} data=${data} lib=${lib} setLib=${setLib} />

      <section class="panel" aria-label="プロットとカット割り">
        <div class="row" style="gap:12px">
          <h2 class="h2">プロットとカット割り</h2>
          <span style="font-size:12px;color:#b8c0cc">${cuts.length}カット · ${mmss(data.total)} · 画像 ${imgCount}/${cuts.length}</span>
          <span class="cap" style="margin-left:auto">行を押すと右に詳細</span>
        </div>
        <div class="table">
          <div style="min-width:640px">
            <div class="trow thead"><span>カット</span><span>画面</span><span>内容・カメラ</span><span>セリフ</span><span style="text-align:right">尺</span></div>
            ${groupByBeat(data).map((g) => html`
              ${g.beat && html`<div class="beat"><b>${g.beat.id}</b>${g.beat.text}</div>`}
              ${g.cuts.map((c) => html`
                <button type="button" class=${'trow cut' + (cut && c.id === cut.id ? ' on' : '')} aria-pressed=${cut && c.id === cut.id} onClick=${() => setCutId(c.id)}>
                  <span style="display:flex;flex-direction:column;gap:4px;align-items:flex-start"><span class="id">${c.id}</span><span class=${'pill ' + (c.image ? 'ok' : 'todo')}>${c.image ? '画像あり' : '画像なし'}</span></span>
                  ${c.image ? html`<img class="thumb" src=${fileUrl(work, c.image)} alt="" />` : html`<span class="thumb empty">画像なし</span>`}
                  <span style="display:flex;flex-direction:column;gap:2px"><span class="what">${c.what}</span><span class="cam">${c.camera}</span></span>
                  <span class="line">${c.lines.length ? c.lines.map((l) => html`<div>${l.who ? l.who + '「' + l.text + '」' : l.text}</div>`) : html`<span class="cam">—</span>`}</span>
                  <span class="dur">${sec(c.duration)}</span>
                </button>`)}`)}
          </div>
        </div>
        <div class="asm">
          <div class="row"><h3 style="font-size:14px;font-weight:800">組み立て</h3><span class="cap">幅は尺に合わせています</span><span class="soon" style="margin-left:auto">Vコン · STEP 7</span></div>
          <div class="tl">
            ${cuts.map((c) => html`
              <button type="button" style=${'flex:' + Math.max(c.duration, 0.5) + ' 1 0'} class=${(c.image ? '' : 'noimg') + (cut && c.id === cut.id ? ' on' : '')} onClick=${() => setCutId(c.id)}>
                <b>${c.id}</b><span>${sec(c.duration)}</span>
              </button>`)}
          </div>
        </div>
      </section>

      <${Detail} work=${work} cut=${cut} />

      <aside style="min-width:0;min-height:0;display:flex;flex-direction:column;gap:12px">
        <section class="panel" style="flex:none" aria-label="ツールを開く">
          <div class="row"><h2 class="h2">ツールを開く</h2><span class="soon" style="margin-left:auto">STEP 4 でつながります</span></div>
          <div class="tools">
            ${TOOLS.map((t) => html`<button type="button" class="tool" disabled>
              <span class="bd" style=${'background:' + t[1]}>${t[0]}</span><span style="min-width:0"><b>${t[2]}</b><small>まだ</small></span></button>`)}
          </div>
        </section>
        <section class="panel scroll" style="flex:1 1 auto" aria-label="開発の段取り">
          <div class="row"><h2 class="h2">開発の段取り</h2><span class="cap" style="margin-left:auto">${PLAN.filter((p) => p[2]).length} / ${PLAN.length}</span></div>
          <ul class="steps">
            ${PLAN.map((p) => html`<li class=${p[2] ? 'done' : 'todo'}>
              <span class="n">STEP ${p[0]}</span><span class="t">${p[1]}</span>
              ${p[2] ? html`<span class="pill ok">動いています</span>` : ''}</li>`)}
          </ul>
          <p class="cap" style="line-height:1.6">台帳（shots.yaml）を書き換えて保存すると、この画面がすぐ変わります。</p>
        </section>
      </aside>
    </div>
    ${error && html`<div class="error" role="alert"><b>台帳が読めません。</b> ${error.text}<br />直して保存すると自動で読み直します。いまは最後に読めた内容を表示しています。</div>`}
  </div>`;
}

function groupByBeat(data) {
  const out = [];
  const byId = Object.fromEntries(data.beats.map((b) => [b.id, b]));
  for (const c of data.cuts) {
    const last = out[out.length - 1];
    const beat = byId[c.beat] || null;
    if (last && last.key === c.beat) last.cuts.push(c);
    else out.push({ key: c.beat, beat, cuts: [c] });
  }
  return out;
}

function Library({ work, data, lib, setLib }) {
  const files = data.library[lib] || [];
  const images = files.filter((f) => f.image);
  const others = files.filter((f) => !f.image);
  return html`
  <aside class="panel scroll" aria-label="ライブラリ">
    <div class="row"><h2 class="h2">ライブラリ</h2><span class="cap" style="margin-left:auto">作品フォルダの中身</span></div>
    <div class="tabs" role="tablist">
      ${LIB_TABS.map((t) => html`<button type="button" role="tab" aria-selected=${lib === t[0]} class=${lib === t[0] ? 'on' : ''} onClick=${() => setLib(t[0])}>${t[1]} ${(data.library[t[0]] || []).length}</button>`)}
    </div>
    <span class="soon" style="align-self:flex-start">ドロップで追加 · STEP 3</span>
    ${files.length === 0 && html`<p class="empty-note">まだありません。作品フォルダの <span class="path">${lib}/</span> にファイルを入れると、ここに出ます。</p>`}
    ${images.length > 0 && html`<div class="grid2">
      ${images.map((f) => html`<div class="tile" title=${f.path}><img class="thumb" src=${fileUrl(work, f.path)} alt="" /><span>${f.name}</span></div>`)}
    </div>`}
    ${others.map((f) => html`<div class="file" title=${f.path}>${f.folder.replace(/^[^/]+\/?/, '') ? f.folder.replace(/^[^/]+\/?/, '') + ' / ' : ''}${f.name}</div>`)}
  </aside>`;
}

function Detail({ work, cut }) {
  if (!cut) {
    return html`<aside class="panel"><h2 class="h2">カット</h2><p class="empty-note">shots.yaml の cuts にカットを書くと、ここに出ます。</p></aside>`;
  }
  return html`
  <aside class="panel scroll" aria-label="カットの詳細">
    <div class="row"><h2 class="h2" style="font-size:18px">カット${cut.id.slice(1)}</h2>
      <span class=${'pill ' + (cut.image ? 'ok' : 'todo')}>${cut.image ? '画像あり' : '画像なし'}</span>
      <span style="margin-left:auto;font-family:ui-monospace,Menlo,monospace;font-weight:700;font-size:12.5px">${sec(cut.duration)}</span></div>
    ${cut.image
      ? html`<img class="big" src=${fileUrl(work, cut.image)} alt=${cut.what} />`
      : html`<div class="big empty"><svg width="22" height="22" viewBox="0 0 18 18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9 3v12M3 9h12"></path></svg>画像はまだありません</div>`}
    <div class="later">
      <button type="button" class="btn" disabled>新しい版をドロップ<span class="soon">STEP 3</span></button>
    </div>
    <dl class="kv">
      <dt>内容</dt><dd>${cut.what || '—'}</dd>
      <dt>カメラ</dt><dd>${cut.camera || '—'}</dd>
      <dt>セリフ</dt><dd>${cut.lines.length ? cut.lines.map((l) => html`<div>${l.who ? l.who + '「' + l.text + '」' : l.text}</div>`) : '—'}</dd>
      <dt>尺</dt><dd>${sec(cut.duration)}</dd>
      <dt>画像</dt><dd class="path">${cut.image_path || '—'}</dd>
    </dl>
    ${cut.note && html`<div class="note"><b style="font-size:12px;color:#b8c0cc">修正メモ</b><div>${cut.note}</div></div>`}
    <div class="later">
      <button type="button" class="btn" disabled>画面で直す<span class="soon">STEP 2</span></button>
      <button type="button" class="btn" disabled>このカットを再生<span class="soon">STEP 7</span></button>
    </div>
  </aside>`;
}

render(html`<${App} />`, document.getElementById('app'));
