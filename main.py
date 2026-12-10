# README: Google Gemini foi utilizado em brainstorming, sendo somente utilizado em geração de códigos se for indicado

# Biblioteca copy: recomendação da IA para manipular os dados
import copy
import random

MAXIMO_TEMPO_EXECUCAO = 65535

def definir_quantidade_processos():
    while True:
        try:
            quantidade = int(input("Digite a quantidade de processos (maior que 1): "))
            if quantidade < 2:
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
                tempo_chegada = int(input("Digite o tempo de chegada (min. 1): "))
                if tempo_chegada < 1:
                    print("Você deve digitar um valor inteiro maior que 0. Tentando novamente...")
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
                print()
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
        tempo_chegada = random.randint(1, 20)
        prioridade = random.randint(0, 20)
        return cls(numero, tempo_execucao, tempo_chegada, prioridade)

# IA Gemini me ajudou a revisar e adicionar o sistema de chegadas para o FCFS, pois eu assumia que todos chegavam em 1
def FCFS(array):
    processos = sorted(copy.deepcopy(array), key=lambda processo: processo.tempo_chegada)
    nao_atendidos = list(processos)
    tempo = 1

    while tempo <= MAXIMO_TEMPO_EXECUCAO and len(nao_atendidos) > 0:
        for processo in processos:
            while tempo < processo.tempo_chegada and tempo <= MAXIMO_TEMPO_EXECUCAO:
                print(f"tempo[{tempo}]: Nenhum processo em execução no momento")
                tempo += 1
            if tempo > MAXIMO_TEMPO_EXECUCAO:
                break
            nao_atendidos.remove(processo)

            while processo.tempo_restante > 0 and tempo <= MAXIMO_TEMPO_EXECUCAO: 
                print(f"tempo[{tempo}]: processo[{processo.numero}] restante={processo.tempo_restante}")
                for processo_pendente in nao_atendidos:
                    if processo_pendente.tempo_chegada <= tempo:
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

# Durante toda a função, foi aplicado a IA Gemini ostensivamente para gerar trechos. Estão marcadas as linhas
def SJF(array, preemptivo):
    processos = copy.deepcopy(array)
    nao_atendidos = list(processos)
    tempo = 1
    processo_atual = None

    while len(nao_atendidos) > 0 and tempo <= MAXIMO_TEMPO_EXECUCAO:
        processos_disponiveis = [processo for processo in nao_atendidos if processo.tempo_chegada <= tempo] # gerada

        if not processos_disponiveis:
            print(f"tempo[{tempo}]: Nenhum processo em execução no momento")
            tempo += 1
            continue

        if preemptivo or processo_atual is None or processo_atual.tempo_restante == 0: # gerada
            processo_atual = None
            for processo in processos_disponiveis:
                if processo_atual is None or processo.tempo_restante < processo_atual.tempo_restante:
                    processo_atual = processo
        print(f"tempo[{tempo}]: processo[{processo_atual.numero}] restante={processo_atual.tempo_restante}")
        processo_atual.tempo_restante -= 1

        for processo_pendente in processos_disponiveis:
            if processo_pendente != processo_atual:
                processo_pendente.tempo_espera += 1
        if processo_atual.tempo_restante == 0:
            nao_atendidos.remove(processo_atual)
            processo_atual = None

        tempo += 1
    tempo_medio_espera = 0
    quantidade_processos = len(processos)
    for processo in processos:
        print(f"Processo[{processo.numero}]: tempo_espera={processo.tempo_espera}")
        tempo_medio_espera += processo.tempo_espera
    print(f"Tempo médio de espera: {(tempo_medio_espera / quantidade_processos):.1f}")

# IA Gemini revisou
def prioridade(array, preemptivo):
    processos = copy.deepcopy(array)
    nao_atendidos = list(processos)
    tempo = 1
    processo_atual = None

    while len(nao_atendidos) > 0 and tempo <= MAXIMO_TEMPO_EXECUCAO:
        processos_disponiveis = [processo for processo in nao_atendidos if processo.tempo_chegada <= tempo]

        if not processos_disponiveis:
            print(f"tempo[{tempo}]: Nenhum processo em execução no momento")
            tempo += 1
            continue

        if preemptivo or processo_atual is None or processo_atual.tempo_restante == 0: # mesmo trecho que foi gerado, só arrumei a verificação pra prioridade
            processo_atual = None
            for processo in processos_disponiveis:
                if processo_atual is None or processo.prioridade < processo_atual.prioridade:
                    processo_atual = processo
        print(f"tempo[{tempo}]: processo[{processo_atual.numero}] restante={processo_atual.tempo_restante}")
        processo_atual.tempo_restante -= 1

        for processo_pendente in processos_disponiveis:
            if processo_pendente != processo_atual:
                processo_pendente.tempo_espera += 1
        if processo_atual.tempo_restante == 0:
            nao_atendidos.remove(processo_atual)
            processo_atual = None

        tempo += 1
    tempo_medio_espera = 0
    quantidade_processos = len(processos)
    for processo in processos:
        print(f"Processo[{processo.numero}]: tempo_espera={processo.tempo_espera}")
        tempo_medio_espera += processo.tempo_espera
    print(f"Tempo médio de espera: {(tempo_medio_espera / quantidade_processos):.1f}")

# IA Gemini revisou e me ajudou na lógica
def round_robin(array, quantum):
    processos = copy.deepcopy(array)
    nao_atendidos = list(processos)
    tempo = 1
    processo_atual = None
    fila = []
    contador = 0

    while len(nao_atendidos) > 0 and tempo <= MAXIMO_TEMPO_EXECUCAO:
        for processo in nao_atendidos:
            if processo.tempo_chegada == tempo:
                fila.append(processo)
        if processo_atual is None and not fila:
            print(f"tempo[{tempo}]: Nenhum processo em execução no momento")
            tempo += 1
            continue
        if processo_atual is None:
            processo_atual = fila.pop(0)
            contador = 0
        print(f"tempo[{tempo}]: processo[{processo_atual.numero}] restante={processo_atual.tempo_restante}")
        processo_atual.tempo_restante -= 1
        contador += 1

        for processo_pendente in fila:
            processo_pendente.tempo_espera += 1

        if processo_atual.tempo_restante == 0:
            nao_atendidos.remove(processo_atual)
            processo_atual = None
            contador = 0
        elif contador == quantum:
            fila.append(processo_atual)
            processo_atual = None
            contador = 0

        tempo +=1
    tempo_medio_espera = 0
    quantidade_processos = len(processos)
    for processo in processos:
        print(f"Processo[{processo.numero}]: tempo_espera={processo.tempo_espera}")
        tempo_medio_espera += processo.tempo_espera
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
        except ValueError:
            print("Digite um valor válido. Tentando novamente...")
            print()
            continue
        match entrada:
            case 1:
                for num in range(qtd_processos):
                    processo = Processo.criar_manual(num)
                    lista_processos.append(processo)
                break
            case 2:
                for num in range(qtd_processos):
                    processo = Processo.criar_random(num)
                    lista_processos.append(processo)
                break
            case _:
                print("Digite uma opção válida. Tentando novamente...")
                print()
    return lista_processos

def main():
    lista = alimentar_processos()

    while True:
        print()
        print("===== PROGRAMA =====")
        print("(1) - FCFS")
        print("(2) - SJF Preemptivo")
        print("(3) - SJF Não-Preemptivo")
        print("(4) - Prioridade Preemptivo")
        print("(5) - Prioridade Não-Preemptivo")
        print("(6) - Round-Robin")
        print("(7) - Imprime lista de processos")
        print("(8) - Popular processos")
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
                SJF(lista, True)
            case 3:
                SJF(lista, False)
            case 4:
                prioridade(lista, True)
            case 5:
                prioridade(lista, False)
            case 6:
                while True:
                    try:
                        quantum = int(input("Digite um número inteiro igual ou maior que 1 para ser o Quantum no Round-Robin: "))
                        if quantum < 1:
                            print("Digite um valor válido. Tentando novamente...")
                            print()
                        else:
                            break
                    except ValueError:
                        print("Digite um número inteiro. Tentando novamente...")
                        print()
                round_robin(lista, quantum)
            case 7:
                for processo in lista:
                    print(f"Processo[{processo.numero}]: tempo_execucao={processo.tempo_execucao} tempo_chegada={processo.tempo_chegada} prioridade={processo.prioridade}")
            case 8:
                lista = alimentar_processos()
            case 9:
                print("Saíndo do sistema...")
                break
            case _:
                print("Digite uma opção válida. Tentando novamente...")
                print()

main()