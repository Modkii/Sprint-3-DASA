# main.py - Programa principal com menu interativo

import os
from fila import Fila
from pilha import Pilha
from busca import busca_sequencial, busca_binaria
from ordenacao import merge_sort, quick_sort
from relatorio import gerar_relatorio
from dataset_utils import read_dataset, adicionar_insumo, remover_insumo
from datetime import datetime

def mostrar_menu():
    """
    Exibe o menu principal do sistema e retorna a opção escolhida pelo usuário.

    Returns:
        str: Opção escolhida pelo usuário.
    """
    print("===== MENU - CONTROLE DE INSUMOS =====")
    print("1. Mostrar histórico de consumo (Fila)")
    print("2. Mostrar últimos consumos (Pilha)")
    print("3. Buscar insumo")
    print("4. Ordenar insumos")
    print("5. Gerar relatório CSV")
    print("6. Adicionar insumo")
    print("7. Remover insumo")
    print("8. Registrar consumo de insomo")
    print("0. Sair")
    return input("Escolha uma opção: ").strip()

def pausar():
    """
    Pausa a execução do programa até que o usuário pressione ENTER.
    Limpa a tela após a pausa.
    """
    input("\n👉 Pressione ENTER para voltar ao menu...")
    os.system("cls" if os.name == "nt" else "clear")

def main():
    """
    Função principal do programa.
    Executa o loop do menu e chama as funcionalidades conforme a opção escolhida.
    """
    # limpa tela no início
    os.system("cls" if os.name == "nt" else "clear")

    while True:
        opcao = mostrar_menu()

        if opcao == "1":
            insumos = read_dataset()
            fila = Fila()
            for item in insumos:
                fila.enfileirar(item)
            print("\n📌 Histórico (Fila):")
            for i in fila.mostrar():
                print(i)
            pausar()

        elif opcao == "2":
            insumos = read_dataset()
            pilha = Pilha()
            for item in insumos:
                pilha.empilhar(item)
            print("\n📌 Últimos consumos (Pilha):")
            for i in pilha.mostrar():
                print(i)
            pausar()

        elif opcao == "3":
            insumos = read_dataset()
            nome = input("Digite o nome do insumo para buscar: ").strip()
            print("\n🔍 Busca Sequencial:")
            idx = busca_sequencial(insumos, nome)
            print(insumos[idx] if idx != -1 else "Não encontrado!")

            print("\n🔍 Busca Binária (após ordenar por nome):")
            insumos_ordenados = merge_sort(insumos, chave="nome")
            idx = busca_binaria(insumos_ordenados, nome)
            print(insumos_ordenados[idx] if idx != -1 else "Não encontrado!")
            pausar()

        elif opcao == "4":
            insumos = read_dataset()
            print("\n📊 Ordenação")
            print("a) Por quantidade (Merge Sort)")
            print("b) Por validade (Quick Sort)")
            escolha = input("Escolha (a/b): ").strip().lower()

            if escolha == "a":
                ordenados = merge_sort(insumos, chave="quantidade")
            else:
                ordenados = quick_sort(insumos, chave="validade")

            print("\n📌 Insumos ordenados:")
            for item in ordenados:
                print(item)
            pausar()

        elif opcao == "5":
            insumos = read_dataset()
            if insumos:
                gerar_relatorio(insumos)
            else:
                print("⚠️ Dataset vazio. Nenhum relatório gerado.")
            pausar()

        elif opcao == "6":
            print("\n➕ Adicionar insumo")
            data = pedir_data()
            nome = input("Nome do insumo: ").strip()
            try:
                quantidade = int(input("Quantidade: ").strip())
            except ValueError:
                print("Quantidade inválida. Use um número inteiro.")
                pausar()
                continue
            validade = pedir_data()
            adicionar_insumo(data, nome, quantidade, validade)
            print(f"✅ Insumo '{nome}' adicionado.")
            pausar()

        elif opcao == "7":
            print("\n🗑️ Remover insumo")
            nome = input("Nome do insumo a remover: ").strip()
            print("1) Remover todas as ocorrências com esse nome")
            print("2) Remover apenas na data específica (nome + data)")
            modo = input("Escolha (1/2): ").strip()
            if modo == "2":
                data = input("Data (YYYY-MM-DD): ").strip()
                removidos = remover_insumo(nome, data=data)
            else:
                removidos = remover_insumo(nome)
            if removidos > 0:
                print(f"🗑️ {removidos} registro(s) removido(s).")
            else:
                print("⚠️ Nenhum registro encontrado para remoção.")
            pausar()

        elif opcao == "8":
            insumos = read_dataset()
            if not insumos:
                print("⚠️ Nenhum insumo disponível para consumo.")
                pausar()
                continue

            print("\n📦 Insumos disponíveis:")
            nomes = sorted(set([i["nome"] for i in insumos]))
            for idx, nome in enumerate(nomes, 1):
                print(f"{idx}. {nome}")

            escolha = input("Escolha o insumo pelo número: ").strip()
            try:
                idx = int(escolha) - 1
                if idx < 0 or idx >= len(nomes):
                    raise ValueError
            except ValueError:
                print("❌ Escolha inválida.")
                pausar()
                continue

            nome = nomes[idx]
            data = pedir_data()
            try:
                quantidade_consumida = int(input("Quantidade consumida: ").strip())
            except ValueError:
                print("❌ Quantidade inválida.")
                pausar()
                continue

            # Busca o insumo pelo nome e data
            encontrado = False
            for insumo in insumos:
                if insumo["nome"] == nome and insumo["data"] == data:
                    encontrado = True
                    if insumo["quantidade"] >= quantidade_consumida:
                        insumo["quantidade"] -= quantidade_consumida
                        print(f"✅ Consumo de {quantidade_consumida} '{nome}' registrado na data {data}.")
                        if insumo["quantidade"] == 0:
                            insumos.remove(insumo)
                            print(f"🗑️ Insumo '{nome}' removido do estoque (quantidade zerada).")
                    else:
                        print(f"❌ Quantidade insuficiente! Disponível: {insumo['quantidade']}")
                    break

            if not encontrado:
                print("❌ Insumo não encontrado para a data informada.")

            # Atualiza o CSV
            from dataset_utils import salvar_csv
            salvar_csv(insumos)

            pausar()

        elif opcao == "0":
            print("👋 Saindo do programa...")
            break

        else:
            print("❌ Opção inválida, tente novamente.")
            pausar()

def pedir_data():
    """
    Solicita ao usuário uma data no formato YYYY-MM-DD e valida o formato.

    Returns:
        str: Data válida no formato YYYY-MM-DD.
    """
    while True:
        data = input("Data (YYYY-MM-DD): ").strip()
        try:
            # tenta converter para datetime
            datetime.strptime(data, "%Y-%m-%d")
            return data
        except ValueError:
            print("❌ Data inválida! Use o formato correto: YYYY-MM-DD")

if __name__ == "__main__":
    main()





