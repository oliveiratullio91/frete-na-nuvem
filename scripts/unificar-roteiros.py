"""Reúne as falas dos dois apresentadores, na ordem dos 12 slides."""
from argparse import ArgumentParser
from functools import partial
from html import escape
import json
from pathlib import Path
import re
import shutil

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'demonstracao/falas-apresentacao.json').read_text(encoding='utf-8'))
BLOCKS = {b['id']: b for b in DATA['blocos']}
OUT = ROOT / 'output/pdf/Roteiro_Unificado_Tassiana_e_Tullio.pdf'
COPY = ROOT / 'Apresentacao_e_roteiros' / OUT.name
WIDTH, HEIGHT = A4
MARGIN = 44
CONTENT = WIDTH - 2 * MARGIN
NAVY = colors.HexColor('#122D49')
INK = colors.HexColor('#172636')
MUTED = colors.HexColor('#4D5F71')
SPEAKERS = {
    'Tassiana Oliveira': colors.HexColor('#087780'),
    'Tullio Oliveira': colors.HexColor('#3159A4'),
}
PAGES = [
    ('Abertura, conceito e demanda', ['s1', 's2', 's3']),
    ('Funcionamento, ferramentas e aplicações', ['s4', 's5', 's6']),
    ('Vantagens e apresentação do projeto', ['s7', 's8']),
    ('Demonstração: pedido comum e frete grátis', ['s9a', 's9b', 's9c']),
    ('Demonstração: erro, JSON e volta aos slides', ['s9d', 's9e', 's9f']),
    ('Código, testes e conclusão', ['s10', 's11', 's12']),
]
FALLBACK = (
    'Se a consulta falhar, use o vídeo ou as capturas como testes já registrados. '
    'Informe a dependência da rede e do ViaCEP e retome no slide 10. '
    'Se exibir os 3 minutos do vídeo, ajuste o tempo total.'
)

QUICK_PAGES = [
    ('Abertura e funcionamento', ['s1', 's2', 's3', 's4']),
    ('Ferramentas, usos e projeto', ['s5', 's6', 's7', 's8']),
    ('Slide 9 | Demonstração', ['s9b', 's9c', 's9d', 's9e']),
    ('Código, testes e conclusão', ['s10', 's11', 's12']),
]


for name, filename in [('Arial', 'arial.ttf'), ('Arial-Bold', 'arialbd.ttf'), ('Arial-Italic', 'ariali.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts') / filename)))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-Bold')

STYLES = {
    'title': ParagraphStyle('title', fontName='Arial-Bold', fontSize=22, leading=26, textColor=NAVY, spaceAfter=5),
    'page_title': ParagraphStyle('page_title', fontName='Arial-Bold', fontSize=17, leading=21, textColor=NAVY, spaceAfter=8),
    'subtitle': ParagraphStyle('subtitle', fontName='Arial', fontSize=10.5, leading=14, textColor=MUTED, spaceAfter=6),
    'small': ParagraphStyle('small', fontName='Arial', fontSize=9.3, leading=12.6, textColor=MUTED, spaceAfter=7),
    'band': ParagraphStyle('band', fontName='Arial-Bold', fontSize=9.7, leading=12, textColor=colors.white),
    'h2': ParagraphStyle('h2', fontName='Arial-Bold', fontSize=14, leading=18, textColor=NAVY, spaceBefore=6, spaceAfter=3),
    'time': ParagraphStyle('time', fontName='Arial', fontSize=9.2, leading=12, textColor=MUTED, spaceAfter=7),
    'action': ParagraphStyle('action', fontName='Arial', fontSize=10.2, leading=13.5, textColor=INK),
    'tag': ParagraphStyle('tag', fontName='Arial-Bold', fontSize=9, leading=12, textColor=NAVY, spaceBefore=7, spaceAfter=4),
    'speech': ParagraphStyle('speech', fontName='Arial', fontSize=11.5, leading=15.3, textColor=INK, spaceAfter=6),
    'cue': ParagraphStyle('cue', fontName='Arial-Italic', fontSize=9.8, leading=13, textColor=MUTED, spaceAfter=13),
}


def tc(seconds):
    return f'{seconds // 60:02}:{seconds % 60:02}'


def p(text, style='speech'):
    return Paragraph(escape(text), STYLES[style])


def speech_for(block):
    """Usa a revisão do unificado, quando disponível, preservando a fala individual."""
    return block.get('fala_unificada', block['fala'])


def link(label, url):
    return Paragraph(
        f'<link href="{escape(url, quote=True)}" color="#087780"><u>{escape(label)}</u></link>',
        STYLES['small'],
    )


def section(block, quick=False):
    accent = SPEAKERS[block['pessoa']]
    interval = f"{tc(block['inicio'])} - {tc(block['fim'])}"
    labels = [
        p(f"SLIDE {block['slide']}", 'band'),
        p(f"QUEM FALA: {block['pessoa'].upper()}", 'band'),
    ]
    widths = [87, CONTENT - 87]
    if quick:
        labels.append(p(interval, 'band'))
        widths = [87, CONTENT - 180, 93]
    band = Table([labels], colWidths=widths, hAlign='LEFT')
    band.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), accent),
        ('LEFTPADDING', (0, 0), (-1, -1), 9),
        ('RIGHTPADDING', (0, 0), (-1, -1), 9),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    action_label = '<b>Na tela.</b> ' if quick else '<b>AÇÃO NA TELA - NÃO LER EM VOZ ALTA</b><br/>'
    action = Table([[Paragraph(action_label + escape(block['acao']), STYLES['action'])]],
                   colWidths=[CONTENT], hAlign='LEFT')
    action.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F0F5F8')),
        ('LINEBEFORE', (0, 0), (0, -1), 2, accent),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    flows = [band, p(block['titulo'], 'h2')]
    if not quick:
        flows.append(p(f"Tempo sugerido: {interval} | {block['fim'] - block['inicio']} segundos", 'time'))
    flows += [action, p('FALA' if quick else 'FALA - ' + block['pessoa'].upper(), 'tag')]
    flows += [p(paragraph) for paragraph in speech_for(block)]
    if quick:
        flows.append(Spacer(1, 8))
    else:
        flows.append(p('PASSAGEM: ' + block['depois'], 'cue'))
    return KeepTogether(flows)


def frame_page(canvas, doc, *, edition, page_count):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.setFont('Arial-Bold', 8)
    canvas.drawString(MARGIN, HEIGHT - 27, 'COMPUTAÇÃO SERVERLESS / ROTEIRO UNIFICADO / ' + edition)
    canvas.setStrokeColor(colors.HexColor('#CFDCE4'))
    canvas.line(MARGIN, HEIGHT - 33, WIDTH - MARGIN, HEIGHT - 33)
    canvas.setFillColor(MUTED)
    canvas.setFont('Arial', 8.5)
    canvas.drawString(MARGIN, 25, 'Tassiana Oliveira e Tullio Oliveira')
    canvas.drawRightString(WIDTH - MARGIN, 25, f'{doc.page} / {page_count}')
    canvas.restoreState()


def normalize(text):
    return re.sub(r'\s+', ' ', text).strip()


def verify_sources():
    """Confere a base individual e a presença das falas revisadas do unificado."""
    for block in DATA['blocos']:
        speech = speech_for(block)
        if not isinstance(speech, list) or not speech or any(not isinstance(t, str) or not t.strip() for t in speech):
            raise ValueError(f"Fala inválida no unificado: {block['id']}")
    for person in SPEAKERS:
        source = ROOT / 'Apresentacao_e_roteiros' / f'Roteiro_Gravacao_{person.split()[0]}.pdf'
        source_text = normalize(' '.join(page.extract_text() for page in PdfReader(source).pages))
        for block in DATA['blocos']:
            if block['pessoa'] == person:
                for paragraph in block['fala']:
                    if normalize(paragraph) not in source_text:
                        raise ValueError(f"Fala não encontrada no PDF de origem: {block['id']}")


def quick_blocks():
    source = ROOT / 'demonstracao/falas-ate-5-minutos.json'
    revisions = json.loads(source.read_text(encoding='utf-8'))
    ordered_ids = [block_id for _, ids in QUICK_PAGES for block_id in ids]
    if revisions.keys() != set(ordered_ids):
        raise ValueError('As falas curtas devem corresponder aos blocos do roteiro.')
    blocks = {}
    elapsed = 0
    for block_id in ordered_ids:
        revision = revisions[block_id]
        end = elapsed + revision['segundos']
        blocks[block_id] = dict(BLOCKS[block_id], inicio=elapsed, fim=end,
                                acao=revision['acao'], fala_unificada=[revision['fala']])
        elapsed = end
    if elapsed > 300 or sorted({block['slide'] for block in blocks.values()}) != list(range(1, 13)):
        raise ValueError('O roteiro curto precisa cobrir 12 slides em até 5 minutos.')
    return blocks, elapsed


def main(quick=False):
    if quick:
        blocks, duration = quick_blocks()
    else:
        verify_sources()
        blocks, duration = BLOCKS, DATA['duracao_segundos']
    pages = QUICK_PAGES if quick else PAGES
    edition = 'ATÉ 5 MINUTOS' if quick else 'LINGUAGEM SIMPLES'
    output = OUT.with_name('Roteiro_Unificado_Ate_5_Minutos.pdf') if quick else OUT
    destination = COPY.with_name(output.name)
    output.parent.mkdir(parents=True, exist_ok=True)
    document = BaseDocTemplate(
        str(output), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=46, bottomMargin=43,
        title=f'Roteiro unificado - {edition.capitalize()} - Tassiana e Tullio',
        author='Tassiana Oliveira e Tullio Oliveira',
        subject='Falas simples e naturais na ordem dos 12 slides, com apresentador, ações e passagens',
    )
    frame = Frame(MARGIN, 43, CONTENT, HEIGHT - 89, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    on_page = partial(frame_page, edition=edition, page_count=len(pages))
    document.addPageTemplates(PageTemplate(id='unificado', frames=frame, onPage=on_page))
    story = []
    for index, (heading, block_ids) in enumerate(pages):
        if index:
            story.append(PageBreak())
            story.append(p(heading, 'page_title'))
        elif quick:
            story += [
                p('Roteiro unificado em até 5 minutos', 'title'),
                p('Computação Serverless | Tassiana Oliveira e Tullio Oliveira', 'subtitle'),
                p(f'12 slides em cerca de {tc(duration)}, com demonstração. Margem até 05:00: {300 - duration} segundos.', 'small'),
                p('Leia apenas o trecho marcado como FALA. Os horários começam no primeiro slide e incluem as trocas e os cliques.', 'small'),
            ]
        else:
            story += [
                p('Roteiro unificado', 'title'),
                p('Computação Serverless | Tassiana Oliveira e Tullio Oliveira', 'subtitle'),
                p(f"Linguagem simples | 12 slides | Cerca de {tc(DATA['duracao_segundos'])}, com pausas e demonstração.", 'small'),
                p('Confira o slide e quem fala em cada faixa. Leia o texto sob FALA; AÇÃO e PASSAGEM orientam a apresentação. Os tempos incluem pausas e navegação.', 'small'),
            ]
        if quick and block_ids[0] == 's9b':
            demo_end = tc(blocks['s9e']['fim'])
            story += [
                p('Deixem o site aberto antes da apresentação. Os botões de teste já preenchem os dados e fazem a consulta.', 'small'),
                link('Abrir Frete na Nuvem', DATA['url_demo']),
                p(f'Se a consulta falhar, demorar mais de 10 segundos ou o relógio chegar a {demo_end}, voltem ao slide 10 e mostrem os resultados registrados na tabela do slide 11.', 'small'),
            ]
        elif block_ids[0] == 's9a':
            story += [
                p('Os próximos seis blocos correspondem ao slide 9, com o site na tela. Tassiana começa e Tullio assume após o pedido comum.', 'small'),
                link('Abrir Frete na Nuvem', DATA['url_demo']),
            ]
        story += [section(blocks[block_id], quick=quick) for block_id in block_ids]
        if not quick and index == len(pages) - 1:
            story += [p('Apoio para a apresentação', 'h2'), p(FALLBACK, 'small')]
            story += [link('Página publicada - Frete na Nuvem', DATA['url_demo']), link('Apresentação editável no Canva', DATA['url_canva'])]
    document.build(story)
    reader = PdfReader(output)
    if len(reader.pages) != len(pages):
        raise ValueError(f'Paginação inesperada: {len(reader.pages)} páginas, esperado {len(pages)}')
    for page_index, (_, block_ids) in enumerate(pages):
        text = normalize(reader.pages[page_index].extract_text())
        for block_id in block_ids:
            block = blocks[block_id]
            required = [f"SLIDE {block['slide']}", f"QUEM FALA: {block['pessoa'].upper()}", block['acao'], *speech_for(block)]
            if not quick:
                required.append(block['depois'])
            for expected in required:
                if normalize(expected) not in text:
                    raise ValueError(f'Conteúdo ausente ou separado da identificação: {block_id}, página {page_index + 1}')
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(output, destination)
    print(json.dumps({'pdf': str(destination), 'paginas': len(reader.pages), 'slides': 12,
                      'blocos': len(blocks), 'tempo_estimado_segundos': duration}, ensure_ascii=True))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--ate-5-minutos', action='store_true', help='Gera a versão curta para apresentar em até cinco minutos.')
    main(quick=parser.parse_args().ate_5_minutos)
