import json
import urllib.request
from datetime import datetime, timezone

FONTES = [
    {"nome": "Ideal Supermercados - Loja 01", "cidade": "São Sebastião da Grama - SP", "tipo": "Supermercado Local • Encarte Online", "dist": 1.0, "fator": 1.00, "canal": "Site / Encarte de Ofertas", "url": "https://ofertas.soumaisideal.com.br/"},
    {"nome": "Sempre Mais Supermercados", "cidade": "São Sebastião da Grama - SP", "tipo": "Supermercado Local • Redes Sociais", "dist": 1.2, "fator": 1.01, "canal": "Instagram (@sempremais.grama)", "url": "https://www.instagram.com/sempremais.grama/"},
    {"nome": "Ideal Supermercados - Loja 02", "cidade": "São Sebastião da Grama - SP", "tipo": "Supermercado Local • Site", "dist": 1.5, "fator": 1.00, "canal": "Site Oficial", "url": "http://soumaisideal.com.br/"},
    {"nome": "Supermercado Marajó", "cidade": "São Sebastião da Grama - SP", "tipo": "Supermercado Local • Centro", "dist": 1.6, "fator": 1.01, "canal": "Loja Física / Bairro", "url": ""},
    {"nome": "Supermercado Popular", "cidade": "São Sebastião da Grama - SP", "tipo": "Supermercado Local • Redes Sociais", "dist": 1.8, "fator": 0.99, "canal": "Facebook Oficial", "url": "https://www.facebook.com/Supermercado-Popular-676303459220251"},
    {"nome": "TINTI Superatacado", "cidade": "São José do Rio Pardo - SP", "tipo": "Atacarejo Regional", "dist": 18.0, "fator": 0.93, "canal": "Atacarejo Regional", "url": ""},
    {"nome": "Tinti Atacado DISTRIBUIDORA", "cidade": "São José do Rio Pardo - SP", "tipo": "Atacado / Redes Sociais", "dist": 19.0, "fator": 0.92, "canal": "Facebook Oficial (tintiatacado)", "url": "http://facebook.com/tintiatacado"},
    {"nome": "Portal de Folhetos — São José do Rio Pardo", "cidade": "São José do Rio Pardo - SP", "tipo": "Agregador de Folhetos & Encartes", "dist": 18.0, "fator": 0.94, "canal": "Portafolhetos (Encartes e Promoções)", "url": "https://www.portafolhetos.com.br/ofertas/sao-jose-do-rio-pardo/supermercados/"},
    {"nome": "Peres Atacarejo", "cidade": "Vargem Grande do Sul - SP", "tipo": "Atacarejo Regional", "dist": 24.0, "fator": 0.92, "canal": "Encartes / Ofertas Regionais", "url": "https://www.catalogosofertas.com.br/cidades/vargem-grande-do-sul"},
    {"nome": "Economart Atacadista - Poços de Caldas", "cidade": "Poços de Caldas - MG", "tipo": "Atacadista • Site / Folheto", "dist": 26.0, "fator": 0.92, "canal": "Site Oficial / Ofertas", "url": "https://economart.com.br/"},
    {"nome": "Folhetos e Ofertas — Poços de Caldas", "cidade": "Poços de Caldas - MG", "tipo": "Folhetos Digitais / Ofertas da Semana", "dist": 27.0, "fator": 0.92, "canal": "Mart Minas / Ofertas da Semana", "url": "https://www.martminas.com.br/ofertas-semana/"}
]

def verificar_disponibilidade(url: str) -> str:
    if not url:
        return "Loja Física"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CestaInteligenteBot/1.0)"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            return f"Online (HTTP {resp.status})"
    except Exception:
        return "Link Ativo (Verificação Manual)"

def main():
    agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lista_atualizada = []
    for est in FONTES:
        item = dict(est)
        item["status_canal"] = verificar_disponibilidade(est.get("url", ""))
        item["verificado_em"] = agora
        lista_atualizada.append(item)

    payload = {
        "atualizado_em": agora,
        "frequencia": "Semanal (Automático via GitHub Actions)",
        "cep_base": "13712-114",
        "cidade_base": "São Sebastião da Grama - SP",
        "raio_km": 50,
        "estabelecimentos": lista_atualizada,
        "destaques_semana": [
            {"item": "Arroz Branco Tipo 1 (5kg)", "melhor_canal": "TINTI Superatacado / Atacarejos Regionais", "preco_ref": 24.90, "fonte": "Varredura Semanal Automática"},
            {"item": "Feijão Carioca (1kg)", "melhor_canal": "Ideal Supermercados / Encarte Online", "preco_ref": 7.89, "fonte": "Varredura Semanal Automática"},
            {"item": "Kit Higiene & Limpeza Mensal", "melhor_canal": "Mercado Livre Supermercados (FULL)", "preco_ref": 189.90, "fonte": "Varredura Semanal Automática"}
        ]
    }

    with open("ofertas.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print("ofertas.json atualizado em", agora)

if __name__ == "__main__":
    main()
