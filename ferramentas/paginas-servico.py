"""Gera as páginas de serviço (/casamento/, /pre-wedding/, /festas/, ...).

Cada serviço tem a sua página, pra aparecer no Google quando alguém busca, por exemplo,
"fotógrafo de casamento em Ribeirão Preto". Os textos, as horas, as fotos e as perguntas de
cada uma ficam aqui embaixo, em SERVICOS. Mudou algo? Mude aqui e rode:

    python3 ferramentas/paginas-servico.py

Ele reescreve o index.html de cada pasta (não edite esses arquivos à mão: a próxima vez que
o script rodar, a mudança some). As horas e as frases também estão em "Serviços" na página
principal (index.html da raiz): mudou uma, mude a outra. Página nova também entra no sitemap.xml.
"""
import html
import json
import os
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://okaiquemota.com.br/'

# As perguntas que se repetem em mais de um serviço (as mesmas respostas da página principal)
P = {
    'reservar': ('Como faço para reservar a data?', 'Me chama pelo formulário ou pelo WhatsApp, com a data e o local. Se a data estiver livre, ela fica reservada com o sinal de 30% e o contrato assinado. O restante é pago no dia.'),
    'preco': ('Quanto custa?', 'Depende do pacote. Eu mando os valores pelo WhatsApp, junto com a disponibilidade da data. Se nenhum pacote encaixar no que vocês precisam, a gente monta um junto.'),
    'fora': ('Você atende fora de Ribeirão Preto?', 'Atendo. Em Ribeirão Preto, o deslocamento está incluso. Em outras cidades, ele é combinado à parte.'),
    'prazo': ('Em quanto tempo as fotos chegam?', 'Depende do pacote: de 5 dias, num retrato profissional, a 45 dias, num casamento completo. Nos pacotes que têm prévia, as primeiras fotos chegam antes, entre 24 e 72 horas depois.'),
    'entrega': ('Como as fotos são entregues?', 'Numa página feita só para vocês, com a história do dia contada em capítulos, e numa pasta com senha, com todas as fotos em alta resolução para baixar. A pasta fica disponível por 90 dias: baixem e guardem.'),
    'todas': ('Recebo todas as fotos que você tirar?', 'Vocês recebem as fotos selecionadas e editadas, na quantidade do pacote. Os arquivos brutos (RAW) e as fotos que ficam de fora da seleção não fazem parte da entrega.'),
    'posar': ('Não sei posar. E agora?', 'Quase ninguém sabe, e tudo bem. Eu dirijo o ensaio do começo ao fim, com as poses e as expressões, para vocês ficarem à vontade e só aproveitarem.'),
    'horas': ('As horas de cobertura contam a partir de quando?', 'A partir da minha chegada. O making of e o mini ensaio fazem parte do total de horas do pacote. Se a festa se estender, a hora adicional é combinada no dia, conforme a disponibilidade.'),
    'album': ('Você faz álbum impresso?', 'Faço, sob consulta. Me fala na hora do orçamento.'),
    'site': ('Minhas fotos vão aparecer no site ou no Instagram?', 'Só com a sua autorização. E, se um dia você pedir, a foto sai do ar.'),
}

# Fotos: (nome em img/, sem o -1080/-720, alt). As do ensaio de Vinícius & Stefany são -1280/-640.
FOTOS_CASAMENTO = [
    ('vs-08', 'Casal abraçado na luz do fim da tarde, ele beija a testa dela'),
    ('vs-11', 'Casal correndo de mãos dadas na grama'),
    ('vs-16', 'Ela encostada no ombro dele, de olhos fechados'),
    ('vs-03', 'Detalhe de flores cor-de-rosa num galho'),
]
FOTOS_PRE = [
    ('vs-ensaio-05', 'Frente a frente, ela segura o rosto dele com carinho enquanto ele a abraça pela cintura'),
    ('vs-ensaio-02', 'Os dois olhando para a câmera, ela com o braço apoiado no ombro dele'),
    ('vs-ensaio-03', 'Ele a abraça por trás, diante de uma árvore com flores cor-de-rosa'),
    ('vs-ensaio-01', 'Ela de olhos fechados, com o rosto no ombro dele, que olha para ela'),
]
HISTORIA = ('vinicius-e-stefany/', 'Vinícius & Stefany')

# A ordem aqui é a ordem de "Outros serviços" no fim de cada página (a mesma da página principal)
SERVICOS = [
    {
        'pasta': 'casamento', 'nome': 'Casamento', 'tipo': 'Casamento',
        'titulo': 'Fotógrafo de casamento em Ribeirão Preto',
        'descricao': 'Fotografia de casamento em Ribeirão Preto, SP, por Kaique Mota: do making of à festa, de 2h a 8h de cobertura, com as fotos entregues numa página feita para o casal.',
        'frase': 'Do primeiro preparativo à última música: o seu dia contado com naturalidade e atenção aos detalhes.',
        'horas': 'De 2h a 8h de cobertura',
        'texto': [
            'Eu acompanho o dia do jeito que ele acontece: o making of, a cerimônia, os abraços na saída e a festa. Nas fotos posadas, eu conduzo; no resto, fico perto sem atrapalhar, para vocês só aproveitarem.',
            'O making of e o mini ensaio entram dentro das horas do pacote. Em Ribeirão Preto o deslocamento está incluso; em outras cidades, a gente combina à parte.',
        ],
        'fotos': FOTOS_CASAMENTO, 'historia': HISTORIA,
        'perguntas': ['reservar', 'horas', 'prazo', 'entrega', 'todas', 'album', 'fora'],
    },
    {
        'pasta': 'pre-wedding', 'nome': 'Pré-wedding', 'tipo': 'Pré-wedding',
        'titulo': 'Ensaio pré-wedding em Ribeirão Preto',
        'descricao': 'Ensaio pré-wedding em Ribeirão Preto, SP, por Kaique Mota: de 1h a 2h30, para o save the date, o convite, o telão da festa ou só para guardar.',
        'frase': 'O ensaio do casal antes do grande dia: para o save the date, o convite, o telão da festa ou só para guardar.',
        'horas': 'De 1h a 2h30 de ensaio',
        'texto': [
            'É o ensaio de vocês dois, sem a correria do dia do casamento. A gente escolhe junto o lugar e o horário da melhor luz, e eu dirijo do começo ao fim: ninguém precisa saber posar.',
            'As fotos chegam numa página feita só para vocês, prontas para o save the date, o convite ou o telão da festa.',
        ],
        'fotos': FOTOS_PRE, 'historia': HISTORIA,
        'perguntas': ['posar', 'reservar', 'prazo', 'entrega', 'preco', 'fora'],
    },
    {
        'pasta': 'festas', 'nome': 'Festas', 'tipo': 'Festa',
        'titulo': 'Fotógrafo de festas em Ribeirão Preto',
        'descricao': 'Fotografia de festas em Ribeirão Preto, SP, por Kaique Mota: 15 anos, chás, batizados, formaturas e confraternizações, de 3h a 7h de cobertura.',
        'frase': '15 anos, chás, batizados, formaturas e confraternizações: celebrações que merecem ser lembradas.',
        'horas': 'De 3h a 7h de cobertura',
        'texto': [
            'Eu registro a festa inteira: a decoração antes de todo mundo chegar, os convidados, os momentos marcados e o que acontece entre eles.',
            'As fotos chegam numa página feita para vocês, com a história da festa em capítulos, e numa pasta para baixar tudo em alta resolução.',
        ],
        'perguntas': ['reservar', 'horas', 'prazo', 'entrega', 'preco', 'fora'],
    },
    {
        'pasta': 'aniversarios', 'nome': 'Aniversários', 'tipo': 'Aniversário',
        'titulo': 'Fotógrafo de aniversário em Ribeirão Preto',
        'descricao': 'Fotografia de aniversário em Ribeirão Preto, SP, por Kaique Mota: do primeiro aninho aos 80, em casa, salão ou buffet, de 2h a 4h de cobertura.',
        'frase': 'Do primeiro aninho aos 80: festa em casa, salão ou buffet.',
        'horas': 'De 2h a 4h de cobertura',
        'texto': [
            'Parabéns, mesa do bolo, família reunida e os detalhes que vocês prepararam: eu fotografo para que ninguém precise largar a festa para registrar.',
            'Em Ribeirão Preto, o deslocamento está incluso, seja em casa, num salão ou num buffet.',
        ],
        'perguntas': ['reservar', 'horas', 'prazo', 'entrega', 'preco', 'site'],
    },
    {
        'pasta': 'making-of', 'nome': 'Making of', 'tipo': 'Making of',
        'titulo': 'Fotografia de making of em Ribeirão Preto',
        'descricao': 'Making of de noivas, debutantes e formandas em Ribeirão Preto, SP, por Kaique Mota: cabelo, maquiagem e vestido, de 1h30 a 3h30 de cobertura.',
        'frase': 'Os preparativos de noivas, debutantes e formandas: cabelo, maquiagem, vestido e a ansiedade boa antes da festa.',
        'horas': 'De 1h30 a 3h30 de cobertura',
        'texto': [
            'São as horas antes da festa: o cabelo, a maquiagem, o vestido, quem está por perto ajudando. Muita gente diz que esses momentos passam rápido demais; é para isso que eles ficam guardados.',
            'O making of pode ser contratado sozinho ou junto com a cobertura da festa.',
        ],
        'perguntas': ['reservar', 'horas', 'prazo', 'entrega', 'preco', 'fora'],
    },
    {
        'pasta': 'ensaios', 'nome': 'Ensaios', 'tipo': 'Ensaio',
        'titulo': 'Ensaio fotográfico em Ribeirão Preto',
        'descricao': 'Ensaio fotográfico em Ribeirão Preto, SP, por Kaique Mota: individual, casal, gestante, família ou 15 anos, de 1h a 2h, sem pressa.',
        'frase': 'Individual, casal, gestante, família ou 15 anos: um momento só seu, sem pressa.',
        'horas': 'De 1h a 2h de ensaio',
        'texto': [
            'A gente conversa antes sobre o estilo, a roupa e o lugar. No dia, eu dirijo cada pose e cada expressão, então não precisa ter experiência na frente da câmera.',
            'As fotos chegam editadas numa página feita para você, e numa pasta para baixar em alta resolução.',
        ],
        'fotos': FOTOS_PRE[:2], 'historia': HISTORIA,
        'perguntas': ['posar', 'reservar', 'prazo', 'entrega', 'preco', 'site'],
    },
    {
        'pasta': 'marcas', 'nome': 'Marcas e negócios', 'tipo': 'Marca ou negócio',
        'titulo': 'Fotografia para marcas e negócios em Ribeirão Preto',
        'descricao': 'Fotografia para marcas e negócios em Ribeirão Preto, SP, por Kaique Mota: lojas, restaurantes, clínicas e profissionais, de 40 min a 1h30 de sessão.',
        'frase': 'Para lojas, restaurantes, clínicas e profissionais mostrarem o que fazem de melhor.',
        'horas': 'De 40 min a 1h30 de sessão',
        'texto': [
            'Retrato profissional, o espaço, a equipe, os produtos e o trabalho acontecendo: fotos para o site, o Instagram, o Google e o material da empresa.',
            'Num retrato profissional, as fotos chegam em até 5 dias.',
        ],
        'perguntas': ['reservar', 'prazo', 'preco', 'fora', 'posar'],
    },
]


def e(t):
    return html.escape(t, quote=True)


def foto(nome, alt):
    grande, pequena = ('1280', '640') if 'ensaio' in nome else ('1080', '720')
    w, h = (1280, 1600) if grande == '1280' else (1080, 1350)
    sizes = '(max-width: 640px) 50vw, 260px'
    return (
        f'<picture><source type="image/avif" srcset="../img/{nome}-{pequena}.avif {pequena}w, ../img/{nome}-{grande}.avif {grande}w" sizes="{sizes}">'
        f'<img src="../img/{nome}-{grande}.jpg" srcset="../img/{nome}-{pequena}.jpg {pequena}w, ../img/{nome}-{grande}.jpg {grande}w" sizes="{sizes}" '
        f'alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture>'
    )


def pagina(s):
    url = f'{SITE}{s["pasta"]}/'
    contato = f'../?tipo={quote(s["tipo"])}#contato'
    dados = [
        {
            '@context': 'https://schema.org',
            '@type': 'Service',
            'name': s['titulo'],
            'serviceType': s['nome'],
            'description': s['descricao'],
            'url': url,
            'areaServed': {'@type': 'City', 'name': 'Ribeirão Preto'},
            'provider': {'@id': f'{SITE}#fotografia'},
        },
        {
            '@context': 'https://schema.org',
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Kaique Mota · Fotografia', 'item': SITE},
                {'@type': 'ListItem', 'position': 2, 'name': s['nome'], 'item': url},
            ],
        },
        {
            '@context': 'https://schema.org',
            '@type': 'FAQPage',
            'mainEntity': [
                {'@type': 'Question', 'name': P[k][0], 'acceptedAnswer': {'@type': 'Answer', 'text': P[k][1]}}
                for k in s['perguntas']
            ],
        },
    ]
    json_ld = json.dumps(dados, ensure_ascii=False, indent=4).replace('</', '<\\/')

    fotos = ''
    if s.get('fotos'):
        quadros = '\n'.join(f'                <figure class="galeria-foto" data-revela>{foto(n, a)}</figure>' for n, a in s['fotos'])
        link, quem = s['historia']
        fotos = f'''
        <section class="secao wrap" id="fotos" aria-labelledby="fotos-titulo">
            <div class="cabeca" data-revela>
                <h2 class="titulo" id="fotos-titulo">Fotos</h2>
                <p class="sub">De {e(quem)}. <a class="link" href="../{link}">Ver a história completa</a></p>
            </div>
            <div class="galeria">
{quadros}
            </div>
        </section>
'''
    else:
        fotos = '''
        <section class="secao wrap" id="fotos" aria-labelledby="fotos-titulo">
            <div class="cabeca" data-revela>
                <h2 class="titulo" id="fotos-titulo">Fotos</h2>
                <p class="sub">Os trabalhos mais recentes estão no Instagram, <a class="link" href="https://www.instagram.com/okaiquemota" target="_blank" rel="noopener">@okaiquemota<span class="visualmente-escondido"> (abre em nova aba)</span></a>.</p>
            </div>
        </section>
'''

    texto = '\n'.join(f'                <p data-revela>{e(t)}</p>' for t in s['texto'])
    perguntas = '\n'.join(
        f'''                <details class="pergunta" data-revela>
                    <summary>{e(P[k][0])}</summary>
                    <p>{e(P[k][1])}</p>
                </details>''' for k in s['perguntas'])
    outros = '\n'.join(
        f'                <li><a class="link" href="../{o["pasta"]}/">{e(o["nome"])}</a></li>'
        for o in SERVICOS if o is not s)

    return f'''<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
    <!-- Página gerada pelo ferramentas/paginas-servico.py: mude os textos lá, não aqui -->
    <meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; base-uri 'none'; form-action 'none'">
    <title>{e(s["titulo"])} · Kaique Mota</title>
    <meta name="description" content="{e(s["descricao"])}">
    <link rel="canonical" href="{url}">
    <meta name="theme-color" content="#ffffff">
    <meta property="og:type" content="website">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{e(s["titulo"])} · Kaique Mota">
    <meta property="og:description" content="{e(s["frase"])}">
    <meta property="og:image" content="{SITE}img/compartilhar.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" href="../assets/img/assinatura.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="../assets/img/icone-180.png">
    <link rel="preload" href="../fontes/tinos-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="../fotografia.css">
    <script src="../fotografia.js" defer></script>
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body>
    <svg class="sprite" aria-hidden="true" focusable="false">
        <symbol id="i-dir" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6"/></symbol>
    </svg>

    <a class="pular" href="#conteudo">Pular para o conteúdo</a>

    <header class="topo">
        <div class="topo-dentro wrap">
            <a class="marca" href="../">Kaique Mota</a>
            <nav class="menu" aria-label="Principal">
                <a class="menu-extra" href="../#trabalhos">Trabalhos</a>
                <a class="menu-extra" href="../#entrega">Entrega</a>
                <a href="../#servicos">Serviços</a>
                <a href="{contato}">Contato</a>
            </nav>
        </div>
    </header>

    <main id="conteudo" tabindex="-1">
        <section class="servico-capa wrap" aria-labelledby="servico-titulo" data-esconde-fixo>
            <nav class="rotulo trilha" aria-label="Você está em"><a href="../#servicos">Serviços</a> <span aria-hidden="true">/</span> <span aria-current="page">{e(s["nome"])}</span></nav>
            <h1 id="servico-titulo">{e(s["titulo"])}</h1>
            <p class="capa-frase">{e(s["frase"])}</p>
            <p class="rotulo">{e(s["horas"])}</p>
            <div class="capa-acoes">
                <a class="botao" href="{contato}">Consultar data</a>
                <a class="link" href="#perguntas">Perguntas <svg class="ic" aria-hidden="true" focusable="false"><use href="#i-dir"></use></svg></a>
            </div>
        </section>

        <section class="secao wrap" aria-label="Como é">
            <div class="sobre-texto">
{texto}
            </div>
        </section>
{fotos}
        <section class="secao wrap" aria-labelledby="como-titulo">
            <div class="cabeca" data-revela>
                <h2 class="titulo" id="como-titulo">Como funciona</h2>
                <p class="sub">Do primeiro contato à entrega das fotos, numa página feita só para vocês. <a class="link" href="../#entrega">Ver como é a entrega</a></p>
            </div>
            <ol class="condicoes">
                <li class="condicao" data-revela>
                    <p class="rotulo">01</p>
                    <h3>Você me chama</h3>
                    <p>Pelo formulário ou pelo WhatsApp, com a data e o local.</p>
                </li>
                <li class="condicao" data-revela>
                    <p class="rotulo">02</p>
                    <h3>Eu mando os pacotes</h3>
                    <p>Com o que cada um inclui, os valores e se a data está livre.</p>
                </li>
                <li class="condicao" data-revela>
                    <p class="rotulo">03</p>
                    <h3>A data fica reservada</h3>
                    <p>Com o sinal de 30% e o contrato assinado.</p>
                </li>
                <li class="condicao" data-revela>
                    <p class="rotulo">04</p>
                    <h3>As fotos chegam</h3>
                    <p>Numa página com a história do dia e o álbum completo em alta resolução.</p>
                </li>
            </ol>
        </section>

        <section class="secao wrap" id="perguntas" aria-labelledby="perguntas-titulo">
            <div class="cabeca" data-revela>
                <h2 class="titulo" id="perguntas-titulo">Perguntas frequentes</h2>
            </div>
            <div class="perguntas">
{perguntas}
            </div>
        </section>

        <section class="secao wrap servico-fim" aria-labelledby="fim-titulo" data-esconde-fixo>
            <div class="cabeca" data-revela>
                <h2 class="titulo" id="fim-titulo">Consultar data</h2>
                <p class="sub">Me conta a data e o local: eu respondo com os pacotes e os valores.</p>
            </div>
            <div class="capa-acoes" data-revela>
                <a class="botao" href="{contato}">Consultar data</a>
            </div>
            <nav class="outros" aria-label="Outros serviços" data-revela>
                <p class="rotulo">Outros serviços</p>
                <ul>
{outros}
                </ul>
            </nav>
        </section>
    </main>

    <a class="botao fixo-contato" id="fixo-contato" href="{contato}" hidden>Consultar data</a>

    <footer class="base wrap" data-esconde-fixo>
        <a href="https://wa.me/5516982157266?text=Oi%2C%20Kaique%21%20Vi%20seu%20site%20e%20quero%20um%20or%C3%A7amento." target="_blank" rel="noopener">WhatsApp (16) 98215-7266<span class="visualmente-escondido"> (abre em nova aba)</span></a>
        <a href="mailto:contato@okaiquemota.com.br">contato@okaiquemota.com.br</a>
        <a href="https://www.instagram.com/okaiquemota" target="_blank" rel="noopener">@okaiquemota<span class="visualmente-escondido"> (abre em nova aba)</span></a>
        <a href="../privacidade.html">Privacidade</a>
        <span>© <span data-ano>2026</span> <a href="../eu/">Kaique Mota</a></span>
    </footer>
</body>
</html>
'''


for s in SERVICOS:
    pasta = os.path.join(RAIZ, s['pasta'])
    os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(pagina(s))
    print(f'{s["pasta"]}/index.html')
