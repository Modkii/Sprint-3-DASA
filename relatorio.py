# relatorio.py - Geração de relatórios

import csv

def gerar_relatorio(dados, nome_arquivo="relatorio.csv"):
    """Gera relatório em CSV"""
    with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=dados[0].keys())
        writer.writeheader()
        writer.writerows(dados)
    print(f"✅ Relatório salvo em {nome_arquivo}")
