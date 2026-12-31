"""Usage: python upgrade.py path/to/your/index.html
Updates the file in place (a .bak copy is kept)."""
import sys, shutil, pathlib

BLOCK = r'''<!-- gitbrief-landing -->
<style>
#gb-land{min-height:100vh;display:flex;flex-direction:column;max-width:1100px;margin:auto;padding:24px}
#gb-land nav{display:flex;justify-content:space-between;align-items:center;gap:16px;font:700 20px "Albert Sans",sans-serif}
.gb-go{border:0;cursor:pointer;border-radius:99px;padding:12px 24px;font:600 15px "Albert Sans",sans-serif;color:#fff;background:linear-gradient(110deg,#006c49,#0369a1);transition:transform .15s,box-shadow .2s}
.gb-go:hover{transform:translateY(-2px);box-shadow:0 12px 30px -10px #38bdf8}
#gb-land main{margin:auto 0;padding:56px 0}
#gb-land h1{font:700 clamp(40px,7vw,80px)/1.05 "Albert Sans",sans-serif;max-width:14ch;letter-spacing:-.02em}
#gb-land main>p{font-size:18px;line-height:1.7;max-width:58ch;margin:24px 0 32px;opacity:.85}
#gb-land ul{margin-top:56px;border-left:3px solid #38bdf8}
#gb-land li{position:relative;padding:12px 0 12px 28px}
#gb-land li::before{content:"";position:absolute;left:-9px;top:18px;width:15px;height:15px;border-radius:50%;background:#4edea3;box-shadow:0 0 14px #4edea3}
#gb-land li b{display:block;font:600 17px "Albert Sans",sans-serif}
.gb-caption{margin-top:6px;font-weight:600;color:#38bdf8}
</style>
<div id="gb-land">
  <nav><span>GitBrief</span><button type="button" class="gb-go">Analyse repos</button></nav>
  <main>
    <h1>Read a developer’s GitHub in one brief</h1>
    <p>GitBrief turns a GitHub username into a clear picture of the developer: what they build, which languages they use and how active they are.</p>
    <button type="button" class="gb-go">See the developer’s profile</button>
    <ul>
      <li><b>Developer persona</b>An AI-written summary based on their repositories and bio.</li>
      <li><b>README summaries</b>Understand any repository without reading the whole file.</li>
      <li><b>Languages and activity</b>A clickable language chart and their longest streak.</li>
    </ul>
  </main>
</div>
<script>
window.addEventListener('DOMContentLoaded', () => {
  const ME = 'BattuNarayana';
  const land = document.getElementById('gb-land');
  const results = document.getElementById('results');
  const app = results.parentElement;
  const input = document.getElementById('username-input');
  const form = document.getElementById('search-form');
  const open = () => {
    land.hidden = true; app.style.display = '';
    input.value = ME;
    form.dispatchEvent(new Event('submit', { cancelable: true }));
    scrollTo(0, 0);
  };
  const caption = () => {
    const link = results.querySelector('h1 + a');
    if (!link || link.textContent.trim().toLowerCase() !== '@' + ME.toLowerCase()) return;
    const box = link.parentElement.parentElement;
    if (!box.querySelector('.gb-caption'))
      box.insertAdjacentHTML('beforeend', '<p class="gb-caption">Developer’s profile: the person behind GitBrief</p>');
  };
  new MutationObserver(caption).observe(results, { childList: true });
  if (new URLSearchParams(location.search).get('q')) { land.hidden = true; caption(); return; }
  app.style.display = 'none';
  land.querySelectorAll('.gb-go').forEach(b => b.addEventListener('click', open));
});
</script>
'''

path = pathlib.Path(sys.argv[1])
s = path.read_text(encoding='utf-8')
if 'gitbrief-landing' in s:
    sys.exit('Already updated.')
shutil.copy(path, str(path) + '.bak')
# Move any code pasted above <!DOCTYPE> (it breaks page rendering) to the end of the body
start = s.find('<!DOCTYPE')
head, s = (s[:start], s[start:]) if start > 0 else ('', s)
i = s.rindex('</body>')
path.write_text(s[:i] + head + BLOCK + s[i:], encoding='utf-8')
print('Updated', path)