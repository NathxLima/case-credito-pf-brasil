"""Renderiza, sem dependências externas, as séries já validadas do BCB."""
from csv import DictReader
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / 'dados/credito_pf.csv').open(encoding='utf-8', newline='') as stream:
    rows = list(DictReader(stream))
months = [r['mes'] for r in rows]
expected = [f'{2024+(9+i)//12}-{(9+i)%12+1:02d}-01' for i in range(25)]
if months != expected:
    raise ValueError('Esperadas 25 competências mensais, de out/2024 a out/2026.')

NAVY, BLUE, RED, INK = '#003B71', '#1565A4', '#B71C1C', '#24364B'
PLOT_TICKS = {0:'out/24',6:'abr/25',12:'out/25',18:'abr/26',24:'out/26'}

def label(x, y, value, size=14, color=INK, weight='normal', anchor='start'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>'

def line(x1, y1, x2, y2, color, width=1):
    return f'<line x1="{x1}" x2="{x2}" y1="{y1}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>'

def panel(x, y, width, height, ticks, series):
    low, high = ticks[0], ticks[-1]
    out = []
    px = lambda i: x + i * width / 24
    py = lambda z: y + height * (high - z) / (high - low)
    for tick in ticks:
        out += [line(x, py(tick), x+width, py(tick), '#DCE5EF'), label(x-12, py(tick)+5, tick, anchor='end')]
    for i, tick in PLOT_TICKS.items():
        out.append(label(px(i), y+height+23, tick, size=13, anchor='middle'))
    for key, color in series:
        observed = [float(row[key]) for row in rows]
        if not all(low <= n <= high for n in observed):
            raise ValueError(f'Série fora da escala: {key}')
        points = ' '.join(f'{px(i):.2f},{py(n):.2f}' for i, n in enumerate(observed))
        out.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<circle cx="{px(24):.2f}" cy="{py(observed[-1]):.2f}" r="4" fill="{color}"/>')
    return out

def save(name, width, height, title, elements):
    target = ROOT / 'graficos' / name
    target.parent.mkdir(exist_ok=True)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">', f'<title>{escape(title)}</title>', '<rect width="100%" height="100%" fill="#FFFFFF" rx="12"/>', '<g font-family="system-ui,Arial,sans-serif">', *elements, '</g>', '</svg>']
    target.write_text('\n'.join(svg)+'\n', encoding='utf-8')

save('atraso.svg', 940, 376, 'Atraso acima de 90 dias, em percentual da carteira', [
    label(32,30,'BRASIL  |  CRÉDITO LIVRE A PESSOAS FÍSICAS',13,NAVY,'bold'),
    label(32,61,'Atraso acima de 90 dias (% da carteira)',25,NAVY,'bold'),
    line(34,92,61,92,RED,3), label(68,97,'Cartão de crédito total',14),
    line(290,92,317,92,BLUE,3), label(324,97,'Crédito livre PF (total)',14),
    *panel(70,124,814,176,[4,6,8,10,12],[('atraso_cartao_pct',RED),('atraso_pf_pct',BLUE)]),
    label(32,354,'Fonte: Banco Central, SGS 21129 e 21112. Dados agregados de mercado.',13),
])
save('concessoes-spread.svg', 940, 297, 'Novas concessões e spread, em escalas separadas', [
    label(32,32,'Novas concessões (R$ bi, nominais)',17,NAVY,'bold'),
    label(487,32,'Spread do crédito livre PF (p.p.)',17,NAVY,'bold'),
    *panel(70,64,363,154,[250,300,350,400],[('concessoes_brl_bi',BLUE)]),
    *panel(511,64,363,154,[35,40,45,50],[('spread_pp',BLUE)]),
    label(32,277,'Fonte: Banco Central, SGS 20662 e 20809. Concessões sem ajuste sazonal.',13),
])
