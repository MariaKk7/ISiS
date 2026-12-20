from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]
d=json.loads((p/'data/protocols.json').read_text(encoding='utf-8'))
(p/'assets/data.js').write_text('const protocols='+json.dumps(d,ensure_ascii=False)+';',encoding='utf-8')
