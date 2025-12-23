# API de Milhas e Voos Executiva ✈️

Uma API poderosa e integrada para monitorar promoções de milhas aéreas e encontrar passagens em classe executiva com preços ou condições excepcionais.

Este projeto unifica o rastreamento de oportunidades de viagem em duas frentes: **Milhas (Award)** e **Voos Pagos (Cash)**, com foco em rotas premium (Brasil -> EUA/Europa).

---

## 🚀 Módulos do Projeto

### 1. Módulo de Milhas (`/promotions`)
Monitora os principais blogs e sites de milhas do Brasil em busca de promoções de transferência bonificada e compra de pontos.

*   **Fontes Monitoradas:**
    *   [Melhores Destinos](https://www.melhoresdestinos.com.br/)
    *   [Passageiro de Primeira](https://passageirodeprimeira.com/)
    *   [Pontos pra Voar](https://pontospravoar.com.br/)
*   **Inteligência:**
    *   Calcula automaticamente o **CPM (Custo por Milheiro)** efetivo da promoção.
    *   Classifica como "EXCELENTE" se o custo for menor que os gatilhos definidos (ex: Azul < R$ 15,00/milheiro).
    *   Filtra apenas promoções relevantes (bônus, transferência, compra).

### 2. Módulo de Voos (`/search-flights`)
Busca passagens em **Classe Executiva** saindo de GRU/VCP/CGB para EUA e Europa, priorizando voos diretos e preços abaixo do mercado.

*   **Fontes de Dados (Estratégia Híbrida):**
    1.  **Amadeus API (Principal):** Fonte oficial de dados globais de aviação. Requer chaves gratuitas (ambiente de teste).
    2.  **Google Flights Scraper (Fallback):** Robô inteligente (Playwright) que busca preços no Google Flights caso a API principal falhe.
    3.  **Award Estimates:** Gera estimativas de custo em milhas para as rotas, baseado nas tabelas fixas ou médias dos programas (Latam, Smiles, TudoAzul).

*   **Regras de Negócio (Thresholds):**
    *   **EUA (Executiva):**
        *   Ida e Volta: **≤ R$ 7.500** (Excelente)
        *   Só Ida: **≤ R$ 3.900** (Excelente)
        *   Milhas: **≤ 90.000** (Excelente)
    *   **Europa (Executiva):**
        *   Ida e Volta: **≤ R$ 9.500** (Excelente)
        *   Só Ida: **≤ R$ 4.900** (Excelente)
        *   Milhas: **≤ 70.000** (Excelente)

---

## 🛠️ Tecnologias Utilizadas

*   **Python 3.13+**
*   **FastAPI** - Framework de alta performance.
*   **Playwright** - Automação de navegador para scraping do Google Flights.
*   **BeautifulSoup4** - Scraping de blogs de milhas.
*   **Amadeus Python SDK / Requests** - Conexão com API oficial de voos.

---

## ⚙️ Instalação e Configuração

### 1. Pré-requisitos
*   Python instalado.
*   Conta gratuita na [Amadeus for Developers](https://developers.amadeus.com/register).

### 2. Instalação
```bash
# Clone o repositório
git clone https://seu-repositorio.git
cd api-milhas

# Crie um ambiente virtual (opcional, mas recomendado)
python -m venv venv
# Ative o venv (Windows: venv\Scripts\activate | Linux/Mac: source venv/bin/activate)

# Instale as dependências
pip install fastapi uvicorn requests beautifulsoup4 playwright python-dotenv
pip install pytest httpx # Para testes

# Instale os navegadores do Playwright (para o scraper do Google Flights)
playwright install chromium
```

### 3. Configuração de Ambiente (.env)
Crie um arquivo `.env` na raiz do projeto com suas credenciais da Amadeus:

```ini
AMADEUS_CLIENT_ID=sua_api_key_aqui
AMADEUS_CLIENT_SECRET=seu_api_secret_aqui
```

### 4. Executando a API
```bash
python main.py
# ou
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
Acesse a documentação automática em: `http://localhost:8000/docs`

---

## 📡 Endpoints

### `GET /promotions`
Retorna lista de promoções de milhas ativas, ordenadas por custo-benefício.
*   **Exemplo de Resposta:**
    ```json
    {
      "status": "success",
      "data": [
        {
          "program": "Azul",
          "title": "Azul oferece até 90% de bônus...",
          "effective_cpm": 14.50,
          "status": "EXCELENTE"
        }
      ]
    }
    ```

### `GET /search-flights`
Busca voos executiva para uma rota específica.
*   **Parâmetros:**
    *   `origin`: Código IATA (ex: GRU)
    *   `destination`: Código IATA (ex: MIA)
    *   `date_from`: Data de ida (DD/MM/YYYY)
    *   `return_from`: Data de volta (opcional)
*   **Exemplo de Uso:**
    `http://localhost:8000/search-flights?origin=GRU&destination=MIA&date_from=20/05/2025`

---

## 🔄 Fluxos de Automação (n8n)

Este projeto foi desenhado para alimentar fluxos de automação no **n8n**. Os arquivos de workflow estão localizados na pasta `Fluxo_Voos_Milhas`:

1.  **Fluxo de Milhas (`Fluxo_Voos_Milhas/Milhas`):**
    *   Consulta `/promotions` periodicamente.
    *   Filtra promoções "EXCELENTE".
    *   Envia alerta no WhatsApp.

2.  **Fluxo de Voos (`Fluxo_Voos_Milhas/Voos/Fluxo_Voos.json`):**
    *   Consulta `/search-flights` para rotas estratégicas.
    *   Aplica regras de negócio (Preço < Threshold e Nonstop).
    *   Verifica duplicidade para não repetir alertas (Cooldown de 6h).
    *   Envia alerta "🔥 EXECUTIVA em REAIS" ou "🔔 EXECUTIVA com PONTOS" via WhatsApp API (Evolution API).

---

## 📝 Créditos e Links Úteis

*   **Amadeus API:** [Documentação Oficial](https://developers.amadeus.com/)
*   **Google Flights:** [Site Oficial](https://www.google.com/travel/flights)
*   **FastAPI:** [Site Oficial](https://fastapi.tiangolo.com/)

**Desenvolvido para caçadores de milhas e viajantes frequentes.** 🌍✈️
