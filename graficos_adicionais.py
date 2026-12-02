"""Gráficos adicionais a partir dos CSVs preparados do recorte principal."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BASE = Path(__file__).resolve().parent
OUT = BASE / 'graficos_adicionais'
OUT.mkdir(exist_ok=True)
ranking = pd.read_csv(BASE / 'dados/ranking.csv')
itens = pd.read_csv(BASE / 'dados/tableau_desempenho.csv')
assert len(itens) == 500 and itens.acerto.sum() == 477
por_materia = itens.groupby(['teste_id', 'nome_curto', 'categoria'], as_index=False).agg(
    acertos=('acerto', 'sum'), avaliados=('acerto', 'count'))
assert por_materia.avaliados.eq(4).all()
por_materia.to_csv(BASE / 'dados/desempenho_por_participante_materia.csv', index=False, encoding='utf-8-sig')
plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':12,
                     'axes.spines.top':False, 'axes.spines.right':False,
                     'axes.spines.left':False, 'figure.facecolor':'white',
                     'savefig.facecolor':'white'})
AZUL = '#22577A'
LARANJA = '#CC7333'
CINZA = '#53616E'
manifesto = []

def base(titulo, subtitulo):
    fig, ax = plt.subplots(figsize=(13.333333, 7.5))
    fig.subplots_adjust(left=.20, right=.94, top=.81, bottom=.16)
    fig.text(.04, .945, titulo, fontsize=23, weight='bold', color='#153349')
    fig.text(.04, .895, subtitulo, fontsize=12, color=CINZA)
    ax.set_axisbelow(True)
    ax.grid(axis='x', color='#E4EAF0', linewidth=.8)
    ax.tick_params(axis='y', length=0, labelsize=12)
    ax.tick_params(axis='x', labelsize=11)
    ax.spines['bottom'].set_color('#CFD7DE')
    return fig, ax

def exportar(fig, nome, titulo, pdf):
    for ext in ['png', 'pdf', 'svg']:
        fig.savefig(OUT / f'{nome}.{ext}', dpi=144)
    pdf.savefig(fig)
    manifesto.append({'arquivo':nome, 'titulo':titulo})
    plt.close(fig)

with PdfPages(OUT / 'Graficos_comparacao_IA.pdf') as pdf:
    for teste, cor in [(1, AZUL), (2, LARANJA)]:
        d = ranking[ranking.teste_id.eq(teste)].copy()
        d = d.sort_values(['resposta_completa','acertos','nome_curto'], ascending=[False,False,True], kind='stable')
        total = int(d.itens_avaliados.sum()); certos = int(d.acertos.sum())
        concluidas = int(d.resposta_completa.sum())
        titulo = f'Teste {teste} — acertos por participante'
        subtitulo = f'{certos}/{total} acertos ({100*certos/total:.2f}%) · {concluidas} aplicações completas de {len(d)} opções registradas'.replace('.', ',')
        fig, ax = base(titulo, subtitulo)
        y = np.arange(len(d))
        for i, (_, row) in enumerate(d.iterrows()):
            if pd.notna(row.acertos):
                ax.barh(i, row.acertos, height=.62, color=cor)
                ax.text(row.acertos+.18, i, f'{int(row.acertos)}/20', va='center', fontsize=12, color='#153349')
            else:
                ax.text(.25, i, 'Sem resposta', va='center', fontsize=12, color=CINZA, style='italic')
        ax.set(yticks=y, yticklabels=d.nome_curto, xlim=(0,22), xlabel='Acertos em 20 questões')
        ax.set_xticks([0,5,10,15,20]); ax.invert_yaxis()
        fig.text(.04,.055,'Coleta: 29/11/2026 · Fonte: consolidado.sqlite, recorte principal · Ausência de resposta não é nota zero.',fontsize=10,color=CINZA)
        exportar(fig, f'teste_{teste}_geral', titulo, pdf)

    materias = [
        ('Lógica de programação','logica'),
        ('Programação em Python','python'),
        ('Banco de dados e SQL','sql'),
        ('Redes de computadores','redes'),
        ('Segurança da informação','seguranca'),
    ]
    for materia, slug in materias:
        p = por_materia[por_materia.categoria.eq(materia)].pivot(index='nome_curto', columns='teste_id', values='acertos')
        # Os 13 participantes com ao menos uma resposta avaliada nesta matéria.
        # DeepSeek/Kimi, sem resposta em ambos os instrumentos, não têm barras.
        p = p.reset_index().sort_values([2,1,'nome_curto'], ascending=[False,False,True], na_position='last', kind='stable')
        titulo = f'{materia} — comparação dos testes'
        fig, ax = base(titulo, 'Quatro questões por matéria em cada teste · Barras em acertos; mesma escala nos cinco gráficos')
        y = np.arange(len(p)); h = .32
        for teste, offset, cor in [(1,-h/2,AZUL),(2,h/2,LARANJA)]:
            vals = p[teste].to_numpy()
            valido = ~np.isnan(vals)
            ax.barh(y[valido]+offset, vals[valido], height=h, label=f'Teste {teste}', color=cor)
            for i, val in enumerate(vals):
                if np.isnan(val):
                    ax.text(.07,y[i]+offset,'Sem resposta',va='center',fontsize=10,color=CINZA,style='italic')
                else:
                    ax.text(val+.045,y[i]+offset,f'{int(val)}/4',va='center',fontsize=10,color='#153349')
        ax.set(yticks=y, yticklabels=p.nome_curto, xlim=(0,4.45), xlabel='Acertos em quatro questões')
        ax.set_xticks([0,1,2,3,4]);ax.invert_yaxis()
        ax.legend(loc='upper center',bbox_to_anchor=(.5,-.105),ncol=2,frameon=False,fontsize=11)
        fig.text(.04,.035,'Coleta: 29/11/2026 · Respostas avaliadas: 13 participantes no Teste 1 e 12 no Teste 2 · GLM sem resposta no Teste 2.',fontsize=9.5,color=CINZA)
        exportar(fig, f'materia_{slug}', titulo, pdf)

(OUT / 'indice.json').write_text(json.dumps(manifesto, ensure_ascii=False, indent=2))
(OUT / 'LEIA-ME.md').write_text('''# Gráficos adicionais

São sete gráficos em PNG (1920×1080), PDF e SVG: desempenho geral do Teste 1, desempenho geral do Teste 2 e comparação por participante em cada uma das cinco matérias. O PDF Graficos_comparacao_IA.pdf reúne as sete páginas.

Cada barra geral representa acertos em 20 questões; cada barra por matéria representa acertos em quatro questões. Cores identificam os testes. Empates são ordenados alfabeticamente, sem critério adicional para desempatar.

Os gráficos usam o mesmo recorte principal do relatório. Teste 1: 257/260 acertos, 13 aplicações completas de 15 opções. Teste 2: 220/240 acertos, 12 completas de 13. Falhas técnicas não recebem nota zero. DeepSeek e Kimi aparecem sem resposta no primeiro gráfico e não foram aplicados no segundo. Não aparecem nos gráficos por matéria porque não há respostas avaliadas em nenhum dos dois testes. GLM tem barras no Teste 1 e ausência explicitada no Teste 2.

São questões diferentes e algumas configurações mudaram entre os instrumentos. Esses gráficos descrevem a coleta; não isolam o efeito da dificuldade nem identificam uma IA universalmente superior.

Para reproduzir, execute python graficos_adicionais.py na pasta do projeto, mantendo dados/ ao lado. A tabela desempenho_por_participante_materia.csv documenta os totais por participante, teste e matéria. O notebook analise.ipynb também inclui esta etapa.
''')
print('Gerados sete gráficos em PNG, PDF e SVG, além de um PDF com as sete páginas.')
