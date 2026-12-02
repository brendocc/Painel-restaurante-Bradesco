Quero implementar a análise "receita_por_tipo_e_unidade()" neste projeto.
Pergunta de negócio que ela responde: Qual unidade fatura mais em mesa, balção e delivery?
Faça nesta ordem:   
1. PLANO: antes de editar, me mostre em tópicos quais arquivos você vai alterar e por quê. Espere eu aprovar.
2. analise.py: crie a função [pivot_table]() usando Pandas e NumPy. Ela deve devolver dicionário ou lista com tipos nativos do Python (use int() e float()), e tratar o caso de dados vazios sem dar erro.
3. server.py: crie a rota que chama a função.
4. TELA: na tela de Resumo, crie um card [tabela | gráfico Plotly do tipo Barras empilhadas| cards de KPI] no mesmo estilo dos cards existentes. fetch com try/catch e mensagem amigável se a API cair.
5. TESTE: rode a função no terminal, chame a rota com curl e confirme que os números da tela batem com os da função.
6. EXPLICAÇÃO: explique a função nova linha por linha, em linguagem simples.