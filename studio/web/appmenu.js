// 画面右上の「⚙ アプリ管理」メニュー：版の表示・更新の確認・今すぐ更新・アプリを停止。
// サーバーの /__anime-studio/ を使う。デスクトップのアイコンで起動したときだけ使える。
import { html, useState, useEffect, useRef, useCallback } from './vendor/preact-htm.js';

const API = '/__anime-studio/';
const CHECK_EVERY = 6 * 60 * 60 * 1000; // 6時間ごとに新しい版を確かめる
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const fmtDate = (iso) => {
  if (!iso) return '';
  const d = new Date(iso);
  if (isNaN(d)) return iso;
  const p = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}/${p(d.getMonth() + 1)}/${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`;
};

async function getJson(name) {
  const r = await fetch(API + name, { cache: 'no-store' });
  const type = r.headers.get('content-type') || '';
  if (!type.includes('application/json')) throw new Error('no endpoint');
  return { status: r.status, body: await r.json() };
}

export function AppMenu() {
  const [info, setInfo] = useState(null);      // null：確かめ中 / false：使えない / {...}
  const [upd, setUpd] = useState(null);        // { behind, changes } か { error }
  const [checking, setChecking] = useState(false);
  const [open, setOpen] = useState(false);
  const [phase, setPhase] = useState('normal'); // normal / updating / stopped / failed
  const [step, setStep] = useState('');
  const [fail, setFail] = useState('');
  const [toast, setToast] = useState('');
  const box = useRef(null);

  const say = useCallback((m) => { setToast(m); setTimeout(() => setToast((t) => (t === m ? '' : t)), 5000); }, []);

  const check = useCallback(async () => {
    setChecking(true);
    try {
      const { body } = await getJson('check-update');
      setUpd(body.ok ? body : { error: body.error || '確かめられませんでした。' });
    } catch (e) {
      setUpd({ error: 'サーバーにつながりませんでした。' });
    } finally {
      setChecking(false);
    }
  }, []);

  // 起動したときと、6時間ごとに確かめる
  useEffect(() => {
    let timer = null;
    getJson('info').then(({ body }) => {
      setInfo(body);
      if (body.can_update) {
        check();
        timer = setInterval(check, CHECK_EVERY);
      }
    }).catch(() => setInfo(false));
    try {
      const v = sessionStorage.getItem('studio.updated');
      if (v !== null) { sessionStorage.removeItem('studio.updated'); say(v ? `最新版（v${v}）に更新しました。` : '最新版に更新しました。'); }
    } catch (e) { /* 使えなくても動く */ }
    return () => timer && clearInterval(timer);
  }, []);

  // メニューの外を押す・Esc で閉じる
  useEffect(() => {
    if (!open) return undefined;
    const onDown = (e) => { if (box.current && !box.current.contains(e.target)) setOpen(false); };
    const onKey = (e) => { if (e.key === 'Escape') setOpen(false); };
    document.addEventListener('mousedown', onDown);
    document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('mousedown', onDown); document.removeEventListener('keydown', onKey); };
  }, [open]);

  const post = (name) => fetch(API + name, { method: 'POST', headers: { 'X-Anime-Studio-Token': info.token } });

  async function doUpdate() {
    if (!window.confirm('制作スタジオを最新版に更新します。\n1〜2分ほどかかり、終わると画面が自動で読み直されます。\n\nこの画面は台帳を読んで表示するだけなので、更新しても作品や台帳は消えません。\nよろしいですか？')) return;
    setOpen(false);
    let r;
    try { r = await post('update'); } catch (e) { say('更新を始められませんでした：サーバーにつながりません。'); return; }
    if (!r.ok && r.status !== 409) {
      const j = await r.json().catch(() => ({}));
      say('更新を始められませんでした：' + (j.error || r.status));
      return;
    }
    window.__studioBusy = true; // 更新中は、画面ファイルが変わっても勝手に読み直さない
    setPhase('updating');
    setStep('更新を始めています…');
    const until = Date.now() + 10 * 60 * 1000;
    while (Date.now() < until) {
      await sleep(1500);
      let st;
      try { st = (await getJson('update-status')).body; } catch (e) { setStep('新しい版に入れ替えています…'); continue; } // 入れ替えの間はつながらない
      if (st.state === 'running') { setStep(st.step || '更新しています…'); continue; }
      if (st.state === 'done' && st.changed) {
        setStep('新しい版を読み込んでいます…');
        try { sessionStorage.setItem('studio.updated', st.version || ''); } catch (e) { /* なくても動く */ }
        location.reload();
        return;
      }
      window.__studioBusy = false;
      if (st.state === 'done') { setPhase('normal'); say('すでに最新です。'); check(); return; }
      setFail(st.error || '更新できませんでした。');
      setPhase('failed');
      check();
      return;
    }
    window.__studioBusy = false;
    setFail('時間がかかりすぎています。くわしくは studio/.run/update.log を見てください。');
    setPhase('failed');
  }

  async function doStop() {
    if (!window.confirm('制作スタジオを停止します。\n\nこの画面は台帳を読んで表示するだけなので、消える作業はありません。\n次に使うときは、デスクトップの「制作スタジオを開く」で起動します。\nよろしいですか？')) return;
    setOpen(false);
    try {
      const r = await post('stop');
      if (!r.ok) throw new Error(String(r.status));
    } catch (e) {
      say('停止できませんでした：' + e.message);
      return;
    }
    window.__studioBusy = true;
    setPhase('stopped');
    setTimeout(() => window.close(), 1200); // アプリとして開いた窓なら閉じる（ふつうのタブはそのまま）
  }

  const ready = !!info;
  const canUpdate = ready && info.can_update;
  const busy = checking || phase !== 'normal';
  const dot = upd && upd.behind > 0;

  return html`
  <div class="appmenu" ref=${box}>
    <button type="button" class="amb" aria-haspopup="true" aria-expanded=${open} onClick=${() => setOpen(!open)}
      title=${dot ? '新しいバージョンがあります' : 'アプリ管理'}>
      <span aria-hidden="true">⚙</span> ${ready ? 'v' + info.version : 'アプリ管理'}
      ${dot && html`<i class="amdot" aria-label="新しいバージョンがあります"></i>`}
    </button>
    ${open && html`
    <div class="ampop" role="dialog" aria-label="アプリ管理">
      <div class="amhead"><b>アプリ管理</b><span class="cap">制作スタジオ</span></div>
      ${ready ? html`
        <dl class="amver">
          <dt>バージョン</dt><dd>v${info.version}</dd>
          <dt>コミット</dt><dd class="mono">${info.commit || '—'}</dd>
          <dt>日付</dt><dd>${fmtDate(info.date) || '—'}</dd>
        </dl>
        ${!canUpdate
          ? html`<p class="amnote">Git で取ってきたフォルダではないので、自動の更新は使えません。</p>`
          : checking && !upd ? html`<p class="amnote">新しいバージョンを確かめています…</p>`
          : upd && upd.error ? html`<p class="amnote warn">更新を確かめられませんでした。${upd.error}</p>`
          : upd && upd.behind > 0 ? html`
            <div class="amnew"><b>新しいバージョンがあります（${upd.behind} 件の変更）</b>
              <ul>${upd.changes.map((c) => html`<li>${c}</li>`)}</ul>
              ${upd.behind > upd.changes.length && html`<span class="cap">ほか ${upd.behind - upd.changes.length} 件</span>`}
            </div>`
          : upd ? html`<p class="amok">✔ 最新です</p>` : ''}
      ` : html`<p class="amnote">${info === null ? '確かめています…' : 'デスクトップのアイコンで起動したときに使えます。'}</p>`}
      <div class="ambtns">
        <button type="button" class="btn primary" disabled=${!canUpdate || busy} onClick=${doUpdate}>⟳ 今すぐ更新</button>
        <button type="button" class="btn" disabled=${!canUpdate || busy} onClick=${check}>${checking ? '確かめています…' : '更新を確認'}</button>
        <button type="button" class="btn danger" disabled=${!ready || busy} onClick=${doStop}>■ アプリを停止</button>
      </div>
      ${ready && html`<p class="cap" style="line-height:1.55">この画面は台帳を読んで表示するだけなので、更新・停止で作業は消えません。</p>`}
    </div>`}
    ${phase === 'updating' && html`
      <div class="amcover" role="alertdialog" aria-live="polite"><div class="amcard">
        <span class="spin" aria-hidden="true"></span><b>更新しています…</b>
        <span>${step}</span><span class="cap">終わると自動で読み直します。このままお待ちください。</span>
      </div></div>`}
    ${phase === 'failed' && html`
      <div class="amcover" role="alertdialog"><div class="amcard">
        <b>更新できませんでした</b><span>${fail}</span>
        <span class="amok">今までの版はそのまま使えます。</span>
        <button type="button" class="btn" onClick=${() => setPhase('normal')}>閉じる</button>
      </div></div>`}
    ${phase === 'stopped' && html`
      <div class="amcover" role="alertdialog"><div class="amcard">
        <b>停止しました。このタブは閉じて大丈夫です</b>
        <span class="cap">次に使うときは、デスクトップの「制作スタジオを開く」を押してください。</span>
      </div></div>`}
    ${toast && html`<div class="amtoast" role="status">${toast}</div>`}
  </div>`;
}
