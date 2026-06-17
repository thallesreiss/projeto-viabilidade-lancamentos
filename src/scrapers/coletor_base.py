import asyncio
import json
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

async def mapear_lancamentos_recife():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        
        print("Acessando o portal imobiliário VivaReal...")
        url_alvo = "https://www.vivareal.com.br/venda/pernambuco/recife/apartamento_residencial/?lancamento=true"
        await page.goto(url_alvo, wait_until="domcontentloaded")
        await asyncio.sleep(5)
        
        imoveis_extraidos = []
        pagina_atual = 1
        
        # Iniciando o Loop de Paginação
        while True:
            print(f"\n--- Processando Página {pagina_atual} ---")
            
            print("Rolando a página para acionar o carregamento (Lazy Load)...")
            for _ in range(3):
                await page.evaluate("window.scrollBy(0, 800)")
                await asyncio.sleep(1)
            
            # Captura o HTML da página atual
            html = await page.content()
            soup = BeautifulSoup(html, 'html.parser')
            
            cards = soup.find_all('li')
            anuncios_nesta_pagina = 0
            
            for card in cards:
                try:
                    # Buscando o preço pelas classes identificadas
                    preco_tag = card.find('span', class_=lambda c: c and 'text-neutral-130' in c and 'font-bold' in c)
                    if not preco_tag or "R$" not in preco_tag.text:
                        continue 
                    
                    preco = preco_tag.text.strip()
                    # Puxa todo o texto limpo de dentro do card
                    textos_do_card = list(card.stripped_strings)

                    imoveis_extraidos.append({
                        "preco_identificado": preco,
                        "dados_completos": " | ".join(textos_do_card)
                    })
                    anuncios_nesta_pagina += 1
                except Exception as e:
                    continue
                    
            print(f"Coletados {anuncios_nesta_pagina} anúncios nesta página. Total acumulado: {len(imoveis_extraidos)}")
            
            # LÓGICA DE CLIQUE NA PRÓXIMA PÁGINA (Atualizada com a sua inspeção)
            try:
                botao_proxima = page.locator('a[aria-label="próxima página"]')
                
                if await botao_proxima.count() > 0:
                    aria_disabled = await botao_proxima.get_attribute("aria-disabled")
                    
                    if aria_disabled == "true":
                        print("Chegamos na última página! O botão 'Próxima' está bloqueado.")
                        break
                    else:
                        print("Clicando no botão 'Próxima página'...")
                        await botao_proxima.click()
                        pagina_atual += 1
                        
                        # Espera a rede estabilizar após o clique
                        await asyncio.sleep(5)
                else:
                    print("Botão 'Próxima página' não foi encontrado no HTML. Encerrando o loop.")
                    break
            except Exception as e:
                print(f"Erro ao tentar mudar de página: {e}")
                break

        await browser.close()

        print(f"\n==================================================")
        print(f"EXTRAÇÃO FINALIZADA! Total geral: {len(imoveis_extraidos)} anúncios.")
        print(f"==================================================")
        
        caminho_arquivo = "data/raw/amostra_lancamentos.json"
        with open(caminho_arquivo, 'w', encoding='utf-8') as f:
            json.dump(imoveis_extraidos, f, ensure_ascii=False, indent=4)
            
        print(f"Base de dados salva em: {caminho_arquivo}")

if __name__ == "__main__":
    asyncio.run(mapear_lancamentos_recife())