# 🏗️ Motor de Viabilidade e Precificação de Lançamentos Imobiliários

## O Problema de Negócio
No mercado imobiliário, a precificação incorreta do metro quadrado de um lançamento pode comprometer o Valor Geral de Vendas (VGV) ou travar a liquidez do ativo. Este projeto desenvolve um pipeline de dados ponta a ponta para otimizar o estudo de viabilidade financeira de novos empreendimentos na cidade do Recife.

O algoritmo cruza dados raspados de imóveis "na planta" com indicadores de custos de engenharia civil para sugerir o preço ótimo de lançamento e projetar a margem bruta do projeto.

## Metodologia Resumida
1. **Coleta:** Web Scraping automatizado de portais imobiliários (foco em lançamentos) utilizando `Playwright`.
2. **Enriquecimento:** Integração de inteligência geoespacial (distância para pólos geradores de tráfego) e dados macroeconômicos (CUB/PE).
3. **Modelagem:** Treinamento de um regressor `XGBoost` para prever o teto comercial do m² na região estudada.
4. **Decisão:** Motor financeiro que calcula `VGV Projetado - Custos Estimados de Obra` para aprovar ou reprovar o estudo de massa.

## Estrutura do Repositório
* `/src/scrapers`: Scripts de automação para extração de dados brutos.
* `/notebooks`: Análise exploratória e validação de hipóteses de negócio.
* `/src/models`: Treinamento, validação e serialização do modelo preditivo.
* `/results`: Rankings de viabilidade e análise de *feature importance*.

## Como Executar
1. Clone o repositório: `git clone https://github.com/thallesreiss/projeto-viabilidade-lancamentos.git`
2. Crie e ative o ambiente virtual: `python -m venv venv` e `source venv/bin/activate` (ou `venv\Scripts\activate` no Windows).
3. Instale as dependências: `pip install -r requirements.txt`
4. Acompanhe a ordem numérica dos notebooks em `/notebooks` para reproduzir o pipeline.

*Consulte o arquivo `LIMITATIONS.md` para entender as restrições do modelo de custos em relação a orçamentos executivos reais.*