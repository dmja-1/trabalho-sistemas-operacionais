# README: Google Gemini foi utilizado em brainstorming, sendo somente utilizado em geração de códigos se for indicado

# Biblioteca copy: recomendação da IA para manipular os dados
import copy
import random

MAXIMO_TEMPO_EXECUCAO = 65535

def definir_quantidade_processos():
    while True:
        try:
            quantidade = int(input("Digite a quantidade de processos (maior que 1): "))
            if quantidade < 1:
                print("Você deve digitar um número inteiro maior que 1. Tentando novamente...")
                print()
            else:
                break
        except ValueError:
            print("Você deve digitar um número inteiro. Tentando novamente...")
            print()
    return quantidade

class Processo:
    def __init__(self, numero, tempo_execucao, tempo_chegada, prioridade):
        self.numero = numero
        self.tempo_execucao = tempo_execucao
        self.tempo_restante = tempo_execucao
        self.tempo_chegada = tempo_chegada
        self.prioridade = prioridade
        self.tempo_espera = 0

    # Foi utilizado o Google Gemini (Hydrogen) para revisar as linhas 28-68, procurando erros de sintaxe e escrita dos prints. Nada foi utilizado para gerar código
    @classmethod
    def criar_manual(cls, i):
        numero = i
        # tempo_execucao
        while True:
            try:
                tempo_execucao = int(input("Digite o tempo de execução: "))
                if tempo_execucao < 1:
                    print("Você deve digitar um valor inteiro igual ou maior que 1. Tentando novamente...")
                    print()
                else:
                    break
            except ValueError:
                print("Você deve digitar um número inteiro. Tentando novamente...")
                print()
        # tempo_chegada
        while True:
            try:
                tempo_chegada = int(input("Digite o tempo de chegada: "))
                if tempo_chegada < 0:
                    print("Você deve digitar um valor inteiro igual ou maior que 0. Tentando novamente...")
                    print()
                else:
                    break
            except ValueError:
                print("Você deve digitar um número inteiro. Tentando novamente...")
                print()
        # prioridade
        while True:
            try:
                prioridade = int(input("Digite o valor de prioridade: "))
                if prioridade < 0:
                    print("Você deve digitar um valor inteiro igual ou maior que 0. Tentando novamente...")
                    print()
                else:
                    break
            except ValueError:
                print("Você deve digitar um número inteiro. Tentando novamente...")
                print()
        return cls(numero, tempo_execucao, tempo_chegada, prioridade)

    # Max dos random.randint foi decidido por decisão arbitrária minha, por motivos de conveniência, podendo ser alterado a vontade
    @classmethod
    def criar_random(cls, i):
        numero = i
        tempo_execucao = random.randint(1, 20)
        tempo_chegada = random.randint(0, 20)
        prioridade = random.randint(0, 20)
        return cls(numero, tempo_execucao, tempo_chegada, prioridade)

def FCFS(array):
    processos = copy.deepcopy(array)
    nao_atendidos = list(processos)
    tempo = 1
    for processo in processos:
        nao_atendidos.remove(processo)
        while processo.tempo_restante > 0:
            print(f"tempo[{tempo}]: processo[{processo.numero}] restante={processo.tempo_restante}")
            for processo_pendente in nao_atendidos:
                processo_pendente.tempo_espera += 1
            tempo += 1
            processo.tempo_restante -= 1
    tempo_medio_espera = 0
    quantidade_processos = 0
    for processo in processos:
        print(f"Processo[{processo.numero}]: tempo_espera={processo.tempo_espera}")
        tempo_medio_espera += processo.tempo_espera
        quantidade_processos += 1
    print(f"Tempo médio de espera: {(tempo_medio_espera / quantidade_processos):.1f}")

def alimentar_processos():
    qtd_processos = definir_quantidade_processos()
    lista_processos = []
    while True:
        print("==== ALIMENTAR PROCESSOS ====")
        print("Digite a opção desejada:")
        print("(1) - entrada manual de processos")
        print("(2) - entrada aleatória de processos")
        print()
        try:
            entrada = int(input())
            break
        except ValueError:
            print("Digite um valor válido. Tentando novamente...")
    match entrada:
        case 1:
            for num in range(qtd_processos):
                processo = Processo.criar_manual(num)
                lista_processos.append(processo)
        case 2:
            for num in range(qtd_processos):
                processo = Processo.criar_random(num)
                lista_processos.append(processo)
        case _:
            print("Digite uma opção válida. Tentando novamente...")
    return lista_processos

lista = alimentar_processos()
FCFS(lista)

def main():
    lista = alimentar_processos()

    while True:
        print()
        print("===== PROGRAMA =====")
        print("(1) - FCFS")
        print("(2) - SJF Preemptivo")
        print("(3) - SJF Nao Preemptivo")
        print("(4) - Prioridade Preemptivo")
        print("(5) - Prioridade Nao Preemptivo")
        print("(6) - Round_Robin")
        print("(7) - Imprime lista de processos")
        print("(8) - Popular processos novamente")
        print("(9) - Sair")
        print()
        while True:
            try:
                escolha = int(input("Selecione a opção desejada: "))
                print()
                break
            except ValueError:
                print("Digite um valor inteiro válido. Tentando novamente...")
                print()
        match escolha:
            case 1:
                FCFS(lista)
            case 2:
                #TODO
                pass
            case 3:
                #TODO
                pass
            case 4:
                #TODO
                pass
            case 5:
                #TODO
                pass
            case 6:
                #TODO
                pass
            case 7:
                #TODO
                pass
            case 8:
                #TODO
                pass
            case 9:
                print("Saíndo do sistema...")
                break
            case _:
                print("Digite uma opção válida. Tentando novamente...")
                print()
