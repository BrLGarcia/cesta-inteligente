# Cesta Inteligente

Aplicação web (PWA) zero-custo com **atualização semanal automática** via GitHub Actions para planejamento de consumo familiar, lista mensal, radar regional em raio de **50 km** a partir de **São Sebastião da Grama - SP (CEP 13712-114)**, calculadora de deslocamento e consulta ao **Mercado Livre Supermercados**.

## Estrutura do Repositório
- `index.html`: Interface principal (lê automaticamente `ofertas.json`).
- `ofertas.json`: Base de estabelecimentos, canais e destaques atualizada toda segunda-feira às 07:00 (BRT).
- `.github/workflows/atualizar_semanal.yml`: Automação agendada no GitHub Actions (custo R$ 0,00).
- `scripts/atualizar_ofertas.py`: Script Python de coleta e atualização semanal.
- `manifest.json` e `sw.js`: Suporte para instalação como PWA.
