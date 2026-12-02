# 2
from pathlib import Path
import sqlite3, json, re, hashlib, platform
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE = Path.cwd()
if not (BASE/'fontes/consolidado.sqlite').exists():
    raise FileNotFoundError('Execute na pasta que contém este notebook e a subpasta fontes.')
for pasta in ['dados','graficos']:
    (BASE/pasta).mkdir(exist_ok=True)
db_path=BASE/'fontes/consolidado.sqlite'
con=sqlite3.connect(f'file:{db_path.as_posix()}?mode=ro',uri=True)
assert con.execute('PRAGMA quick_check').fetchone()[0]=='ok'
assert not con.execute('PRAGMA foreign_key_check').fetchall()
apps=pd.read_sql_query('SELECT * FROM aplicacoes',con)
itens=pd.read_sql_query('SELECT * FROM resultados',con)
questoes=pd.read_sql_query('SELECT * FROM questoes ORDER BY teste_id,questao_id',con)
instrumentos=pd.read_sql_query('SELECT * FROM instrumentos',con)
tent_orig=pd.read_sql_query('SELECT * FROM tentativas',con)
print('Aplicações registradas:',len(apps),'| linhas de itens:',len(itens),'| tentativas registradas:',len(tent_orig))
print('SHA-256 da base:',hashlib.sha256(db_path.read_bytes()).hexdigest())
print('Ambiente:',platform.python_version(),'pandas',pd.__version__,'matplotlib',matplotlib.__version__)

# 4
assert not apps.duplicated(['experimento','participante_id','repeticao']).any()
assert not itens.duplicated(['experimento','participante_id','repeticao','questao_id']).any()
assert not questoes.duplicated(['teste_id','questao_id']).any()
assert questoes.groupby('teste_id').size().eq(20).all()
assert itens.groupby(['experimento','participante_id','repeticao']).size().eq(20).all()
assert set(itens.acerto.dropna().unique()) <= {0,1}
assert itens.gabarito.isin(list('ABCD')).all()
assert itens.loc[itens.acerto.notna(),'alternativa_extraida'].isin(list('ABCD')).all()

instrument_files={1:('prompt_20_questoes.md','gabarito_fontes_20_questoes.md'),2:('prompt_20_questoes_teste_2.md','gabarito_fontes_teste_2.md')}
for t,(p,g) in instrument_files.items():
    ins=instrumentos.loc[instrumentos.teste_id.eq(t)].iloc[0]
    for name,col in [(p,'prompt'),(g,'gabarito_markdown')]:
        raw=(BASE/'fontes'/name).read_bytes()
        assert raw.decode()==ins[col]
        assert hashlib.sha256(raw).hexdigest()==ins['prompt_sha256' if col=='prompt' else 'gabarito_sha256']
    key=dict(re.findall(r'^(\d{2})-([ABCD])$',ins.gabarito_markdown,re.M))
    dbkey=dict(zip(questoes.loc[questoes.teste_id.eq(t),'questao_id'],questoes.loc[questoes.teste_id.eq(t),'gabarito']))
    assert key==dbkey

avaliados=itens.acerto.notna()
assert itens.loc[avaliados,'acerto'].eq(itens.loc[avaliados,'alternativa_extraida'].eq(itens.loc[avaliados,'gabarito']).astype(int)).all()
for _,a in apps.iterrows():
    r=itens[(itens.experimento==a.experimento)&(itens.participante_id==a.participante_id)&(itens.repeticao==a.repeticao)]
    assert r.acerto.count()==a.itens_avaliados
    if r.acerto.notna().any():
        assert r.acerto.sum()==a.acertos
        pares=re.findall(r'(?<!\d)(\d{1,2})\s*[-–—]\s*([ABCD])\b',a.resposta_bruta,re.I)
        assert len(pares)==20
        assert {q.zfill(2):v.upper() for q,v in pares}==dict(zip(r.questao_id,r.alternativa_extraida))
    else:
        assert pd.isna(a.acertos)
print('Verificações de integridade, hashes, gabaritos, notas e extração: aprovadas.')
print('Itens sem nota:',int(itens.acerto.isna().sum()),'| não convertidos em erros.')

nomes={'chatgpt_web':'ChatGPT web','claude_web':'Claude web','copilot_web':'Copilot web','deepseek_web':'DeepSeek web','gemini':'Gemini API','gemma':'Gemma API','glm_flash':'GLM Flash API','gpt_oss':'GPT-oss API','grok_web':'Grok web','kimi_web':'Kimi web','meta_web':'Meta AI web','mistral':'Mistral API','mistral_web':'Mistral web','perplexity_web':'Perplexity web','qwen':'Qwen API','zai_web':'Z.ai web'}
for df in [apps,itens]:
    df['nome_curto']=df.participante_id.map(nomes).fillna(df.participante_id)
    df['teste']=df.teste_id.map({1:'Teste 1',2:'Teste 2'})
apps['modelo_documentado']=apps.modelo_identificado.fillna('').str.strip()
apps.loc[apps.modelo_documentado.str.lower().isin(['não informado','não informado pela plataforma','']),'modelo_documentado']='Não informado'
apps['resposta_completa']=(apps.itens_avaliados==20).astype(int)
apps['registro_aplicacao']=1

# O histórico é preservado. O recorte segue os indicadores existentes no banco.
ap=apps.loc[apps.analise_principal.eq(1)&apps.incluido_analise.eq(1)].copy()
rp=itens.loc[itens.analise_principal.eq(1)&itens.incluido_analise.eq(1)].copy()
rv=rp.loc[rp.acerto.notna()].copy()
print('Aplicações no recorte:',len(ap),'| completas:',int(ap.resposta_completa.sum()),'| itens avaliados:',len(rv))

# 6
resumo=ap.groupby(['teste_id','teste']).agg(opcoes_registradas=('participante_id','size'),aplicacoes_completas=('resposta_completa','sum'),itens_avaliados=('itens_avaliados','sum'),acertos=('acertos','sum')).reset_index()
resumo['percentual_acertos']=100*resumo.acertos/resumo.itens_avaliados
resumo['cobertura_percentual']=100*resumo.aplicacoes_completas/resumo.opcoes_registradas
resumo['notas_maximas']=resumo.teste_id.map(ap.loc[ap.acertos.eq(20)].groupby('teste_id').size()).fillna(0).astype(int)
ranking=ap[['teste_id','teste','participante_id','nome_curto','participante','modalidade','modelo_documentado','status','acertos','itens_avaliados','percentual_acertos','resposta_completa','tempo_aplicacao_s','modo_raciocinio_pesquisa']].copy()
materia=rv.groupby(['teste_id','teste','categoria']).agg(acertos=('acerto','sum'),avaliados=('acerto','count')).reset_index()
materia['percentual_acertos']=100*materia.acertos/materia.avaliados
por_questao=rv.groupby(['teste_id','teste','questao_id','categoria','dificuldade']).agg(acertos=('acerto','sum'),avaliados=('acerto','count')).reset_index()
por_questao['erros']=por_questao.avaliados-por_questao.acertos
por_questao['percentual_acertos']=100*por_questao.acertos/por_questao.avaliados
pareado=ap.loc[ap.itens_avaliados.eq(20)].pivot(index='participante_id',columns='teste_id',values='acertos').dropna()
pareado.columns=['acertos_teste_1','acertos_teste_2']
pareado['nome_curto']=pareado.index.map(nomes)
pareado['delta_pp']=(pareado.acertos_teste_2-pareado.acertos_teste_1)*5
print(resumo.round(2).to_string(index=False))
print('\nComparação dos mesmos',len(pareado),'participantes:')
print(pareado[['acertos_teste_1','acertos_teste_2','nome_curto','delta_pp']].to_string())
print('Taxas pareadas:',(100*pareado[['acertos_teste_1','acertos_teste_2']].sum()/(20*len(pareado))).round(3).to_dict())
print('\nPor matéria:');print(materia.round(2).to_string(index=False))

# 8
reg=[]
for _,row in tent_orig.iterrows():
    j=json.loads(row.resultado_json)
    reg.append({'experimento':row.experimento,'participante_id':row.participante,'repeticao':row.repeticao,'tentativa':row.tentativa,'status':row.status,**{k:j.get(k) for k in ['inicio_utc','fim_utc','data_hora_coleta','http_status','codigo_erro','tipo_erro','mensagem_provedor','erro','tempo_aplicacao_s']}})
tentativas=pd.DataFrame(reg)
tentativas['nome_curto']=tentativas.participante_id.map(nomes).fillna(tentativas.participante_id)
e_meta=pd.read_sql_query('SELECT id,teste_id,rodada,analise_principal FROM experimentos',con).rename(columns={'id':'experimento'})
tentativas=tentativas.merge(e_meta,on='experimento',validate='many_to_one')
tentativas['concluida']=(tentativas.status=='concluida').astype(int)
tentativas['registro_tentativa']=1
tentativas['inicio_local']=pd.to_datetime(tentativas.inicio_utc,utc=True,errors='coerce').dt.tz_convert('America/Sao_Paulo').astype('string')
tentativas['fim_local']=pd.to_datetime(tentativas.fim_utc,utc=True,errors='coerce').dt.tz_convert('America/Sao_Paulo').astype('string')
disponibilidade=tentativas.groupby(['experimento','teste_id','nome_curto','status'],dropna=False).size().reset_index(name='tentativas')
ampliada=tentativas[tentativas.experimento.eq('teste-02-ampliado')]
casos=ampliada[ampliada.participante_id.isin(['gemini','glm_flash'])]
print(casos[['nome_curto','tentativa','status','http_status','codigo_erro','inicio_local']].to_string(index=False))
assert casos.loc[casos.participante_id.eq('gemini'),'concluida'].sum()==1
assert len(casos.loc[casos.participante_id.eq('gemini')])==6
assert len(casos.loc[casos.participante_id.eq('glm_flash')])==7
print('\nGemini: cinco falhas e uma conclusão. GLM Flash: sete falhas sem conclusão nesta rodada.')
print('Esses números descrevem esta coleta e não estimam a confiabilidade geral dos serviços.')

# 10
def salvar(df,nome):
    df.to_csv(BASE/'dados'/nome,index=False,encoding='utf-8-sig',na_rep='')
cols_itens=['experimento','teste_id','teste','rodada','analise_principal','incluido_analise','motivo_exclusao_analise','participante_id','nome_curto','participante','modalidade','modelo_identificado','plano','repeticao','tentativa','modo_raciocinio_pesquisa','questao_id','categoria','dificuldade','alternativa_extraida','gabarito','acerto','status_item','fonte','item_origem','data_hora_coleta','prompt_sha256']
salvar(itens[cols_itens],'resultados.csv')
cols_apps=['experimento','teste_id','teste','rodada','analise_principal','incluido_analise','motivo_exclusao_analise','participante_id','nome_curto','participante','modalidade','modelo_documentado','modelo_solicitado','modelo_retornado','plano','status','repeticao','tentativa','acertos','itens_avaliados','itens_nao_avaliados','itens_previstos','percentual_acertos','cobertura_percentual','resposta_completa','registro_aplicacao','formato_conforme','tempo_aplicacao_s','limite_tokens_saida','modo_raciocinio_pesquisa','observacoes','data_hora_coleta','inicio_utc','fim_utc','http_status','codigo_erro','mensagem_provedor','verificacao_prompt','normalizacoes','prompt_sha256']
salvar(apps[cols_apps],'aplicacoes.csv')
salvar(apps[['experimento','participante_id','repeticao','resposta_bruta','arquivo_origem','arquivo_sha256','bloco_sha256']],'respostas_brutas.csv')
for df,n in [(questoes,'questoes.csv'),(tentativas,'tentativas.csv'),(resumo,'resumo_testes.csv'),(ranking,'ranking.csv'),(materia,'por_materia.csv'),(por_questao,'por_questao.csv'),(pareado.reset_index(),'comparacao_pareada.csv'),(disponibilidade,'disponibilidade.csv')]:salvar(df,n)
# Versão pronta para uma única fonte de visualização, somente respostas principais avaliadas.
salvar(rv[cols_itens],'tableau_desempenho.csv')
salvar(ap[cols_apps],'tableau_cobertura.csv')
salvar(ampliada,'tableau_tentativas_teste2.csv')
# Resumo para publicação: uma linha por aplicação e matéria, mais ausências.
pub=rv.groupby(['teste','participante_id','nome_curto','modalidade','categoria'],as_index=False).agg(Acertos=('acerto','sum'),Itens=('acerto','count'))
pub['Status']='Concluida'
pub['Aplicacao']=pub.teste+'|'+pub.participante_id
sem=ap[ap.resposta_completa.eq(0)].copy()
sem_pub=pd.DataFrame({'teste':sem.teste,'nome_curto':sem.nome_curto,'modalidade':sem.modalidade,'categoria':'Sem resposta','Status':'Sem resposta','Aplicacao':sem.teste+'|'+sem.participante_id})
pub=pd.concat([pub,sem_pub],ignore_index=True).rename(columns={'teste':'Teste','nome_curto':'Participante','modalidade':'Modalidade','categoria':'Materia'})
pub=pub[['Teste','Participante','Modalidade','Materia','Acertos','Itens','Status','Aplicacao']]
for col in ['Acertos','Itens']:pub[col]=pub[col].astype('Int64')
assert len(pub)==128 and pub.Itens.sum()==500 and pub.Acertos.sum()==477
salvar(pub,'tableau_resumo_publicacao.csv')
casos=pd.DataFrame([['Gemini API',5,1,503,None,'20/20'],['GLM Flash API',7,0,429,1305,'Sem resposta']],columns=['Participante','Falhas','Conclusoes','HTTP','Codigo','Nota'])
casos['Codigo']=casos['Codigo'].astype('Int64')
salvar(casos,'tableau_disponibilidade_resumo.csv')
print('Exportados',len(list((BASE/'dados').glob('*.csv'))),'CSVs. Ausências continuam vazias.')

# 12
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'white','savefig.facecolor':'white'})
AZUL='#22577A';LARANJA='#D97732';VERDE='#267463';CINZA='#6B7280'
_figures=[]
def exportar(fig,nome):
    fig.savefig(BASE/'graficos'/f'{nome}.png',dpi=180,bbox_inches='tight')
    fig.savefig(BASE/'graficos'/f'{nome}.pdf',bbox_inches='tight')
    _figures.append(fig)

pp=pareado.sort_values(['acertos_teste_2','nome_curto'],ascending=[True,False])
fig,ax=plt.subplots(figsize=(10,6.5));y=np.arange(len(pp));h=.34
ax.barh(y-h/2,pp.acertos_teste_1,height=h,label='Teste 1',color=AZUL)
ax.barh(y+h/2,pp.acertos_teste_2,height=h,label='Teste 2',color=LARANJA)
ax.set(yticks=y,yticklabels=pp.nome_curto,xlim=(0,22),xlabel='Acertos em 20 questões',title='Comparação dos mesmos 12 participantes')
ax.set_xticks([0,5,10,15,20]);ax.legend(loc='lower right')
for yi,(_,row) in enumerate(pp.iterrows()):
    ax.text(row.acertos_teste_1+.12,yi-h/2,str(int(row.acertos_teste_1)),va='center',fontsize=9)
    ax.text(row.acertos_teste_2+.12,yi+h/2,str(int(row.acertos_teste_2)),va='center',fontsize=9)
fig.tight_layout();exportar(fig,'comparacao_testes')

mapa=rv[rv.teste_id.eq(2)].pivot_table(index='nome_curto',columns='categoria',values='acerto',aggfunc='mean')*100
mapa=mapa.reindex(pp.nome_curto.tolist())
fig,ax=plt.subplots(figsize=(10,6.5));im=ax.imshow(mapa.values,vmin=0,vmax=100,cmap='Blues',aspect='auto')
ax.set_xticks(range(5),['SQL','Lógica','Python','Redes','Segurança']);ax.set_yticks(range(len(mapa)),mapa.index)
for i in range(len(mapa)):
    for j in range(5):
        val=mapa.iloc[i,j];ax.text(j,i,f'{val:.0f}%',ha='center',va='center',color='white' if val>=60 else '#1F2937')
ax.set_title('Teste 2 por participante e matéria');fig.colorbar(im,ax=ax,label='Acerto (%)');fig.tight_layout();exportar(fig,'mapa_materias_teste2')

m=materia[materia.teste_id.eq(2)].sort_values('percentual_acertos')
fig,ax=plt.subplots(figsize=(9,4));ax.barh(m.categoria,m.percentual_acertos,color=AZUL)
ax.set(xlim=(0,108),xlabel='Acerto (%)',title='Teste 2 por matéria')
for i,(_,row) in enumerate(m.iterrows()):ax.text(row.percentual_acertos+1,i,f'{int(row.acertos)}/{int(row.avaliados)}  ({row.percentual_acertos:.1f}%)',va='center',fontsize=10)
fig.tight_layout();exportar(fig,'acerto_materia')

fig,ax=plt.subplots(figsize=(8,3.3));labels=['Gemini API','GLM Flash API']
ax.barh(labels,[5,7],color=LARANJA,label='Sobrecarga registrada')
ax.barh(labels,[1,0],left=[5,7],color=VERDE,label='Resposta concluída')
ax.set(xlim=(0,8),xlabel='Tentativas registradas na rodada ampliada',title='Disponibilidade observada no Teste 2')
ax.text(2.5,0,'5 falhas',ha='center',va='center',color='white');ax.text(5.5,0,'1',ha='center',va='center',color='white');ax.text(3.5,1,'7 falhas',ha='center',va='center',color='white')
ax.legend(loc='lower right');fig.tight_layout();exportar(fig,'tentativas_disponibilidade')

pq=por_questao[por_questao.teste_id.eq(2)]
fig,ax=plt.subplots(figsize=(10,3.6));ax.bar(pq.questao_id,pq.erros,color=LARANJA)
ax.set(xlabel='Questão do Teste 2',ylabel='Erros entre 12 respostas',title='Erros por questão');ax.set_yticks([0,1,2,3]);fig.tight_layout();exportar(fig,'erros_questao')
print('Cinco gráficos exportados em PNG e PDF.')