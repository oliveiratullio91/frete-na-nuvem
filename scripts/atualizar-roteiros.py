"""Gera os roteiros individuais em PDF e Markdown a partir das falas revisadas."""
from pathlib import Path
from html import escape
import json
import re
import shutil

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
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
BLOCKS = {block['id']: block for block in DATA['blocos']}
OUT = ROOT / 'output/pdf'
OUT.mkdir(parents=True, exist_ok=True)
DEMO = DATA['url_demo']
CANVA = DATA['url_canva']
VERSION_LABEL = DATA['versao_slides'] + ' | Falas resumidas'

for name, path in [('Arial', 'arial.ttf'), ('Arial-Bold', 'arialbd.ttf'), ('Arial-Italic', 'ariali.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts') / path)))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-Bold')

NAVY = colors.HexColor('#122D49')
TEAL = colors.HexColor('#087780')
INK = colors.HexColor('#172636')
MUTED = colors.HexColor('#4D5F71')
PALE = colors.HexColor('#EDF5F7')
WIDTH, HEIGHT = A4
MARGIN = 44
CONTENT = WIDTH - MARGIN * 2
STYLES = {
    'title': ParagraphStyle('title', fontName='Arial-Bold', fontSize=23, leading=28, textColor=NAVY, spaceAfter=6),
    'page_title': ParagraphStyle('page_title', fontName='Arial-Bold', fontSize=18, leading=22, textColor=NAVY, spaceAfter=5),
    'subtitle': ParagraphStyle('subtitle', fontName='Arial', fontSize=11, leading=15, textColor=MUTED, spaceAfter=10),
    'h2': ParagraphStyle('h2', fontName='Arial-Bold', fontSize=14, leading=18, textColor=NAVY, spaceBefore=3, spaceAfter=4),
    'time': ParagraphStyle('time', fontName='Arial-Bold', fontSize=9, leading=11, textColor=TEAL, spaceBefore=5, spaceAfter=2),
    'tag': ParagraphStyle('tag', fontName='Arial-Bold', fontSize=9, leading=11, textColor=TEAL, spaceBefore=2, spaceAfter=4),
    'action': ParagraphStyle('action', fontName='Arial', fontSize=10.3, leading=14, textColor=INK),
    'speech': ParagraphStyle('speech', fontName='Arial', fontSize=11.7, leading=15.5, textColor=INK, spaceAfter=6),
    'cue': ParagraphStyle('cue', fontName='Arial-Italic', fontSize=9.8, leading=13, textColor=MUTED, spaceAfter=8),
    'small': ParagraphStyle('small', fontName='Arial', fontSize=9.2, leading=12.5, textColor=MUTED, spaceAfter=6),
    'source': ParagraphStyle('source', fontName='Arial', fontSize=8.5, leading=11.5, textColor=MUTED, spaceAfter=3),
}


def tc(seconds):
    return f'{seconds // 60:02}:{seconds % 60:02}'


def duration_label(seconds):
    minutes, remainder = divmod(seconds, 60)
    return f'{minutes}min' + (f'{remainder:02}s' if remainder else '')


TOTAL_LABEL = duration_label(DATA['duracao_segundos'])
DEMO_SECONDS = sum(b['fim'] - b['inicio'] for b in DATA['blocos'] if b['slide'] == 9)
DEMO_LABEL = duration_label(DEMO_SECONDS)


def para(text, style='speech'):
    return Paragraph(escape(text), STYLES[style])


def action(text, heading='AÇÃO NA TELA - NÃO LER EM VOZ ALTA'):
    cell = Paragraph(f'<b>{heading}</b><br/>{escape(text)}', STYLES['action'])
    box = Table([[cell]], colWidths=[CONTENT], hAlign='LEFT')
    box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), PALE),
        ('BOX', (0, 0), (-1, -1), 0.4, colors.HexColor('#C4DEE4')),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    return [box, Spacer(1, 7)]


def link(label, url):
    return Paragraph(f'<link href="{escape(url, quote=True)}" color="#087780"><u>{escape(label)}</u></link>', STYLES['small'])


def section(block_id):
    b = BLOCKS[block_id]
    label = f"SLIDE {b['slide']} | {tc(b['inicio'])} - {tc(b['fim'])} | {b['fim']-b['inicio']} s"
    flows = [para(label, 'time'), para(b['titulo'], 'h2')]
    flows += action(b['acao'])
    flows += [para('FALA - ' + b['pessoa'].upper(), 'tag')]
    flows += [para(p) for p in b['fala']]
    flows += [para('PASSAGEM: ' + b['depois'], 'cue')]
    return [KeepTogether(flows)]


def other_person_cue(block_id):
    b = BLOCKS[block_id]
    title = f"{tc(b['inicio'])} - {tc(b['fim'])}: {b['pessoa'].split()[0].upper()} CONDUZ A DEMONSTRAÇÃO"
    return [para(title, 'time')] + action(b['acao_apoio'], 'ACOMPANHE O OUTRO APRESENTADOR') + [para(b['passagem_apoio'], 'cue')]


FALLBACK = (
    'Se a consulta falhar, use o vídeo ou as capturas como testes já registrados. '
    'Informe a dependência da rede e do ViaCEP e retome no slide 10. '
    'Se exibir os 3 minutos do vídeo, ajuste o tempo total.'
)

GROUPS = {
    'Tassiana Oliveira': [
        ('Abertura, conceito e demanda', ['s1', 's2', 's3']),
        ('Funcionamento e apresentação do projeto', ['s4', 's8']),
        ('Slide 9: abrir, consultar e passar a fala', ['s9a', 's9b', ('cue', 's9c'), ('cue', 's9d')]),
        ('Acompanhar Tullio e retomar o código', [('cue', 's9e'), ('cue', 's9f'), 's10']),
    ],
    'Tullio Oliveira': [
        ('Ferramentas, aplicações e limites', ['s5', 's6', 's7']),
        ('Slide 9: frete grátis e erro', ['s9c', 's9d']),
        ('Slide 9: JSON e volta à apresentação', ['s9e', 's9f']),
        ('Testes, conclusão e fontes de apoio', ['s11', 's12']),
    ],
}


def make_pdf(person):
    short = person.split()[0]
    path = OUT / f'Roteiro_Gravacao_{short}.pdf'
    backup = OUT / 'anteriores-divisao-pratica-2026-10-22' / path.name
    if path.exists() and not backup.exists():
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, backup)

    def frame_page(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(TEAL)
        canvas.setFont('Arial-Bold', 8.5)
        canvas.drawString(MARGIN, HEIGHT - 29, 'COMPUTAÇÃO SERVERLESS  /  ROTEIRO DE FALA  /  FALAS RESUMIDAS')
        canvas.setFillColor(MUTED)
        canvas.setFont('Arial', 8.5)
        canvas.drawString(MARGIN, 25, person)
        canvas.drawRightString(WIDTH - MARGIN, 25, f'{doc.page} / {len(GROUPS[person])}')
        canvas.restoreState()

    document = BaseDocTemplate(str(path), pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                               topMargin=44, bottomMargin=42, title=f'Roteiro de fala - {person}',
                               author='Tassiana Oliveira e Tullio Oliveira',
                               subject='Falas e ações alinhadas à versão final dos 12 slides; demonstração no slide 9')
    frame = Frame(MARGIN, 43, CONTENT, HEIGHT - 88, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    document.addPageTemplates(PageTemplate(id='roteiro', frames=frame, onPage=frame_page))
    story = []
    for page_index, (heading, block_ids) in enumerate(GROUPS[person]):
        if page_index:
            story += [PageBreak()]
        story += [para(person if page_index == 0 else heading, 'title' if page_index == 0 else 'page_title')]
        if page_index == 0:
            role = ('Abre a apresentação. Slides 1 a 4, 8 e 10. Na prática, abre o site, preenche o CEP e demonstra o pedido comum. Depois passa a tela ao Tullio.'
                    if short == 'Tassiana' else
                    'Slides 5 a 7, 11 e 12. Na prática, assume a tela para demonstrar frete grátis, CEP inexistente e JSON. Faz a conclusão da apresentação.')
            story += [para(VERSION_LABEL + f' | Ensaio: cerca de {TOTAL_LABEL}, incluindo {DEMO_LABEL} de demonstração.', 'subtitle'),
                      para(role, 'small'),
                      para('Leia FALA em voz alta. AÇÃO e PASSAGEM são instruções. Os horários incluem pausas e navegação.', 'small'),
                      link('Abrir página publicada - Frete na Nuvem', DEMO), Spacer(1, 3)]
        else:
            story += [para('Horários contados desde o início da apresentação. Ajustem o ritmo no ensaio.', 'small')]
        if page_index == 1 and short == 'Tullio':
            story += action(
                f"Tassiana abre o site às {tc(BLOCKS['s9a']['inicio'])} e mostra o pedido comum. "
                f"Às {tc(BLOCKS['s9c']['inicio'])}, assuma para frete grátis, erro e JSON. "
                f"Às {tc(BLOCKS['s9f']['inicio'])}, volte à apresentação; Tassiana retoma no slide 10.",
                'PASSAGEM PARA A PARTE PRÁTICA',
            )
        if any((item[1] if isinstance(item, tuple) else item).startswith('s9') for item in block_ids):
            story += [link('Link do slide 9: frete-na-nuvem.cloudflare-purchases.workers.dev', DEMO)]
        for block_id in block_ids:
            if isinstance(block_id, tuple):
                story += other_person_cue(block_id[1])
            else:
                story += section(block_id)
        if page_index == len(GROUPS[person]) - 1 and short == 'Tassiana':
            story += [para('Se a consulta não estiver disponível', 'h2'), para(FALLBACK, 'small')]
        if page_index == len(GROUPS[person]) - 1 and short == 'Tullio':
            story += [para('Se a demonstração precisar de reserva', 'h2'), para(FALLBACK, 'small'),
                      para('Fontes de apoio', 'h2')]
            for source in DATA['fontes']:
                story += [link(source['titulo'], source['url'])]
    document.build(story)
    reader = PdfReader(path)
    if len(reader.pages) != len(GROUPS[person]):
        raise ValueError(f'Paginação inesperada no roteiro de {person}: {len(reader.pages)} páginas')
    normalize = lambda text: re.sub(r'\s+', ' ', text).strip()
    for page_index, (_, block_ids) in enumerate(GROUPS[person]):
        page_text = normalize(reader.pages[page_index].extract_text())
        for block_id in block_ids:
            if isinstance(block_id, tuple):
                continue
            block = BLOCKS[block_id]
            for expected in [f"SLIDE {block['slide']}", block['acao'], block['depois'], *block['fala']]:
                if normalize(expected) not in page_text:
                    raise ValueError(f'Conteúdo ausente ou separado do slide: {person}, {block_id}')
    destination = ROOT / 'Apresentacao_e_roteiros' / path.name
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, destination)
    return path


def make_markdown(person):
    short = person.split()[0].upper()
    role = ('Você começa a apresentação e apresenta os slides 1 a 4, 8 e 10. No slide 9, abre o site, informa o CEP e demonstra o pedido comum. Depois passa o mouse, o teclado e a fala ao Tullio.'
            if short == 'TASSIANA' else
            'Você apresenta os slides 5 a 7, 11 e 12 e faz a conclusão. No slide 9, assume o mouse, o teclado e a fala após o pedido comum de Tassiana. Demonstra frete grátis, CEP inexistente e JSON; depois volta à apresentação.')
    lines = [f'# Roteiro de fala de {person}', '',
             VERSION_LABEL + f'. Plano de ensaio: cerca de {TOTAL_LABEL}, incluindo {DEMO_LABEL} de demonstração ao vivo.', '',
             role, '', '**FALA** é para ler em voz alta. **AÇÃO** e **PASSAGEM** são instruções. Os tempos incluem pausas e navegação; ajustem no ensaio.', '',
             f'Página publicada: {DEMO}', '', f'Apresentação no Canva: {CANVA}', '']
    for heading, block_ids in GROUPS[person]:
        lines += [f'## {heading}', '']
        for block_id in block_ids:
            cue_only = isinstance(block_id, tuple)
            b = BLOCKS[block_id[1] if cue_only else block_id]
            lines += [f"### Slide {b['slide']} | {tc(b['inicio'])} - {tc(b['fim'])} | {b['titulo']}", '',
                      f"**{'TULLIO CONDUZ A DEMONSTRAÇÃO' if cue_only else 'AÇÃO'}:** {b['acao_apoio'] if cue_only else b['acao']}", '']
            if not cue_only:
                lines += ['**FALA:**', ''] + [p + '\n' for p in b['fala']]
            lines += [f"**PASSAGEM:** {b['passagem_apoio'] if cue_only else b['depois']}", '']
    lines += ['## Reserva se a consulta falhar', '', FALLBACK, '', '## Fontes de apoio', '']
    lines += [f"- [{s['titulo']}]({s['url']})" for s in DATA['fontes']]
    path = ROOT / f'demonstracao/ROTEIRO_{short}.md'
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return path


def make_master():
    lines = ['# Apresentação de Computação Serverless', '',
             'Grupo 2. Integrantes: **Tassiana Oliveira** e **Tullio Oliveira**.', '',
             'Roteiro alinhado à versão final de 12 slides, após a revisão visual e de conteúdo. Inclui os eventos da lateral do slide 4, a publicação da página no slide 8 e a confirmação dos testes no slide 11. O link da aplicação está no slide 9, em **Abrir Frete na Nuvem**. A demonstração principal acontece ao vivo; o vídeo de 3 minutos fica como reserva.', '',
             '## Arquivos para ensaiar', '',
             '- `demonstracao/ROTEIRO_TASSIANA.md`: falas e ações da Tassiana.',
             '- `demonstracao/ROTEIRO_TULLIO.md`: falas e ações do Tullio.',
             f"- `output/pdf/Roteiro_Gravacao_Tassiana.pdf`: falas resumidas, com {len(GROUPS['Tassiana Oliveira'])} páginas.",
             f"- `output/pdf/Roteiro_Gravacao_Tullio.pdf`: falas resumidas, com {len(GROUPS['Tullio Oliveira'])} páginas.",
             '- `Apresentacao_e_roteiros/Roteiro_Unificado_Tassiana_e_Tullio.pdf`: roteiro unificado com slide, apresentador e falas resumidas.',
             '- `output/pdf/Computacao_Serverless_Atualizada.pdf`: apresentação exportada, com link clicável no slide 9.', '',
             'Tassiana inicia a apresentação; Tullio faz a conclusão. Os dois operam a aplicação no slide 9. Os PDFs mantêm os nomes anteriores. A versão com falas longas foi preservada em `output/pdf/anteriores-falas-longas-2026-10-28/`.', '',
             '## Ordem e tempo sugeridos', '',
             f'Tempo total estimado: **{TOTAL_LABEL}**, incluindo cerca de **{DEMO_LABEL}** de demonstração. Os horários incluem pausas e navegação; ajustem o ritmo no ensaio.', '',
             '| Intervalo | Slide | Pessoa | Conteúdo |', '| --- | --- | --- | --- |']
    lines += [f"| {tc(b['inicio'])} - {tc(b['fim'])} | {b['slide']} | {b['pessoa'].split()[0]} | {b['titulo']} |" for b in DATA['blocos']]
    lines += ['', '## Preparação', '',
              '1. Abra a apresentação no Canva ou o PDF atualizado. Teste o link sublinhado do slide 9 antes da aula.',
              '2. Deixe o site carregado em outra aba como reserva. Os campos começam vazios.',
              '3. Tassiana abre o site e opera o pedido comum. Ao terminar, passa o mouse, o teclado e a fala ao Tullio. Ele opera e narra frete grátis, CEP inexistente e JSON.',
              '4. Deixe o vídeo e as capturas salvos localmente. O vídeo é uma montagem de capturas reais e continua sem áudio até que as vozes sejam gravadas.', '',
              f'Página pública: {DEMO}', '', f'Apresentação no Canva: {CANVA}', '',
              '## Slide 9: quando abrir e quando voltar', '',
              f"Por volta de **{tc(BLOCKS['s9a']['inicio'])}**, Tassiana clica em **Abrir Frete na Nuvem** no slide 9. Mantenham a apresentação aberta; se o site abrir na mesma aba, usem Voltar ao concluir.", '',
              '| Ordem | Quem opera e fala | Ação | Resultado esperado |', '| --- | --- | --- | --- |',
              '| 1 | Tassiana | CEP 01001000, peso 2, pedido 120,00; consultar | São Paulo/SP; frete R$ 24,00; total R$ 144,00 |',
              '| 2 | Tullio | Manter CEP e peso; pedido 250,00; consultar | Frete R$ 0,00; total R$ 250,00 |',
              '| 3 | Tullio | CEP 99999999, peso 2, pedido 120,00; consultar | CEP não encontrado; HTTP 404 |',
              '| 4 | Tullio | Abrir Veja a execução serverless; clicar Pedido comum; depois Ver os dados enviados e recebidos | HTTP 200; entrada, endereço, cálculo, identificador e horário |', '',
              'Aguardem a resposta antes de descrever o resultado. No erro, o JSON não contém endereço e cálculo completos; por isso, voltem a **Pedido comum** antes de mostrar o JSON de sucesso.', '',
              f"Após o pedido comum, por volta de **{tc(BLOCKS['s9c']['inicio'])}**, Tassiana passa a fala, o mouse e o teclado a Tullio. Ele demonstra frete grátis, CEP inexistente e JSON. Por volta de **{tc(BLOCKS['s9f']['inicio'])}**, volta à apresentação e avança para o **slide 10**. Tassiana retoma por volta de **{tc(BLOCKS['s10']['inicio'])}**. Tullio apresenta os slides 11 e 12 e conclui.", '',
              '## Se o site ou o ViaCEP falhar', '', FALLBACK, '',
              '## O que explicar com precisão', '',
              'A busca de endereço é real. As tarifas e os prazos são fictícios. A função não cria pedidos nem realiza pagamentos. O navegador envia os dados; o Worker consulta o ViaCEP e calcula. O histórico fica só na memória da aba. O tempo exibido inclui rede e navegador e não demonstra capacidade de escala.', '',
              'O slide 10 é um recorte sobre a consulta, não o código completo. A versão completa inclui validação, tratamento de erros e regra de frete. O caso Coca-Cola Freestyle do slide 6 é específico; não descreve todos os sistemas da empresa.', '',
              '## Vídeo de reserva', '',
              f"`demonstracao/ROTEIRO_NARRACAO.md` mantém a narração do vídeo de 3 minutos. É separado das falas resumidas ao vivo. As legendas estão em `demonstracao/video/LEGENDAS_NARRACAO.srt`. Se o vídeo completo substituir a demonstração de {DEMO_LABEL}, estimem cerca de **{duration_label(DATA['duracao_segundos'] - DEMO_SECONDS + 180)}** no total.", '',
              '## Entrega', '',
              'Incluam os dois nomes completos e o tema Computação Serverless. Somente um integrante deve enviar a atividade. Usem o PDF atualizado para a apresentação e anexem o vídeo apenas se solicitado ou utilizado.', '',
              '## Fontes oficiais', '']
    lines += [f"- [{s['titulo']}]({s['url']})" for s in DATA['fontes']]
    lines += ['- [ViaCEP](https://viacep.com.br/)', '',
              '## Evidências da publicação', '',
              'O endereço público foi publicado e testado. Os sete testes com consulta real ao ViaCEP estão em `output/rota-solar/testes-publicacao-2026-10-21.json`: cinco regiões, gratuidade a partir de R$ 200 e CEP inexistente. São verificações funcionais, sem teste de carga.', '']
    (ROOT / 'ROTEIRO.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    results = []
    for person in GROUPS:
        results += [str(make_pdf(person)), str(make_markdown(person))]
    make_master()
    print(json.dumps({'arquivos': results, 'duracao_segundos': DATA['duracao_segundos']}, ensure_ascii=True))
