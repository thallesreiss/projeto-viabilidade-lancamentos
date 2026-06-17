# Limitações e Riscos do Modelo de Viabilidade

Este repositório contém um modelo preditivo focado em estimar o Valor Geral de Vendas (VGV) para novos empreendimentos. No entanto, é fundamental destacar as seguintes limitações técnicas e de negócio:

1. **Estimativa de Custos de Construção:** O cálculo de margem bruta utiliza o Custo Unitário Básico (CUB/PE) histórico como *proxy*. Esta métrica não substitui orçamentos executivos detalhados ou metodologias de modelagem da informação da construção, que consideram especificidades arquitetônicas, geológicas e logísticas do canteiro de obras.
2. **Volatilidade Macroeconômica:** O modelo assume um cenário de estabilidade relativa nos preços dos insumos base (aço, cimento). Choques abruptos na cadeia de suprimentos não estão previstos no motor atual.
3. **Viés de Amostragem do Scraper:** A coleta de dados focou em agregadores online de alta volumetria. Empreendimentos de altíssimo padrão *off-market* ou vendidos exclusivamente via networking direto das construtoras podem estar sub-representados na base de treino.
4. **Precisão Geoespacial:** O enriquecimento por coordenadas depende da precisão dos anúncios originais. Algumas construtoras ocultam o CEP exato na fase de pré-lançamento, exigindo interpolação para o centroide do bairro.