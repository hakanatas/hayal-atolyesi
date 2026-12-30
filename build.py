"""hayal-atolyesi.html kaynağından, GitHub Pages'in yayınladığı index.html dosyasını üretir."""
from pathlib import Path

here = Path(__file__).parent
s = (here / "hayal-atolyesi.html").read_text(encoding="utf-8")
i = s.index('<header class="topbar">')
(here / "index.html").write_text(f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Ortaokul görsel sanatlar dersi için etkileşimli atölye: ebru, renk karışımı, sanat akımları, denge, çini, perspektif, takım oyunları ve yaratıcı görevler.">
<style>body{{margin:0}}img{{max-width:100%}}:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}</style>
{s[:i]}</head>
<body>
{s[i:]}
</body>
</html>
''', encoding="utf-8")
