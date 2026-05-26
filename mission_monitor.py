# -*- coding: utf-8 -*-
"""
Sistema de Monitoramento de Missão Espacial
Disciplina: Programação Aplicada
Linguagem: Python 3.x
"""

import os
import sys
import time
import random
import datetime

# Força o terminal a usar UTF-8 (corrige erro no Windows/cp1252)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# ==============================================================================
# CONFIGURACOES DE CORES (Bonus: Cores no Terminal via ANSI Escape Codes)
# ==============================================================================
class Colors:
    HEADER    = '\033[95m'   # Roxo
    OKBLUE    = '\033[94m'   # Azul
    OKCYAN    = '\033[96m'   # Ciano
    OKGREEN   = '\033[92m'   # Verde
    WARNING   = '\033[93m'   # Amarelo
    FAIL      = '\033[91m'   # Vermelho
    ENDC      = '\033[0m'    # Reset de cor
    BOLD      = '\033[1m'
    DIM       = '\033[2m'

# ==============================================================================
# ESTRUTURAS DE DADOS GLOBAIS
# ==============================================================================

# VETOR (Lista) -- armazena o historico de todas as leituras da sessao
historico: list = []

# DICIONARIO -- armazena os dados mais recentes lidos pelos sensores
dados_atuais: dict = {
    "temperatura": None,       # graus C (float)
    "energia": None,           # % (float, 0-100)
    "comunicacao": None,       # 0 = falha | 1 = OK (int)
    "status_operacional": "AGUARDANDO DADOS"
}

# CONSTANTES -- limites operacionais definidos pelo enunciado
LIMITE_TEMP_ALTA     = 80.0   # Temperatura > 80 -> superaquecimento
LIMITE_ENERGIA_BAIXA = 20.0   # Energia < 20     -> economia de energia

SEP  = "=" * 58   # Linha separadora simples
SEP2 = "-" * 58   # Linha separadora secundaria

# ==============================================================================
# FUNCOES AUXILIARES
# ==============================================================================
def limpar_tela() -> None:
    """Limpa o terminal no Windows (cls) e em sistemas Unix (clear)."""
    os.system('cls' if os.name == 'nt' else 'clear')


def animar_texto(texto: str, delay: float = 0.025) -> None:
    """Bonus: efeito maquina de escrever, caractere por caractere."""
    for char in texto:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def animar_carregamento(mensagem: str = "Processando", segundos: int = 2) -> None:
    """Bonus: indicador de progresso animado com pontos."""
    print(f"{Colors.OKCYAN}{mensagem}", end="", flush=True)
    for _ in range(segundos * 3):
        time.sleep(0.33)
        print(".", end="", flush=True)
    print(f" OK{Colors.ENDC}")


def calcular_status_operacional(temp: float, energia: float, com: int) -> str:
    """
    Funcao pura que determina o status operacional da missao
    com base nos tres parametros monitorados.
    Retorna uma string descritiva.

    Usa estrutura condicional em cadeia (if / elif / else).
    """
    alertas = 0   # Contador inteiro simples

    # Verificacoes conforme tabela do enunciado
    if temp > LIMITE_TEMP_ALTA:
        alertas += 1
    if energia < LIMITE_ENERGIA_BAIXA:
        alertas += 1
    if com == 0:
        alertas += 1

    if alertas == 0:
        return "NOMINAL [OK]"
    elif alertas == 1:
        return "ATENCAO [!]"
    else:
        return "EMERGENCIA [!!!]"


def cor_para_status(status: str) -> str:
    """Retorna o codigo de cor ANSI correspondente ao status."""
    if "NOMINAL" in status:
        return Colors.OKGREEN
    elif "ATENCAO" in status:
        return Colors.WARNING
    else:
        return Colors.FAIL


def imprimir_cabecalho(titulo: str) -> None:
    """Imprime um cabecalho formatado e padronizado para cada tela."""
    limpar_tela()
    print(f"{Colors.OKBLUE}{Colors.BOLD}")
    print(f"  {SEP}")
    print(f"  {titulo}")
    print(f"  {SEP}")
    print(f"{Colors.ENDC}")


# ==============================================================================
# FUNCIONALIDADE 1 -- INSERIR DADOS (entrada manual do usuario)
# ==============================================================================
def inserir_dados() -> None:
    """
    Recebe dados digitados pelo usuario (simulando sensores),
    valida cada campo e os salva no dicionario global e no vetor historico.

    Estruturas usadas: dicionario, lista (append), try/except, if/elif/else.
    """
    imprimir_cabecalho("  [1] INSERCAO DE DADOS DOS SENSORES")

    try:
        # -- Leitura dos tres sensores --
        temp    = float(input("  Temperatura da nave (graus C)       : "))
        energia = float(input("  Nivel de energia (0 a 100%)         : "))
        com_raw = input("  Comunicacao (1 = OK  /  0 = Falha)  : ").strip()

        # -- Validacao e correcao dos valores --
        energia = max(0.0, min(100.0, energia))   # clamp entre 0 e 100

        if com_raw in ('0', '1'):
            com = int(com_raw)
        else:
            print(f"  {Colors.WARNING}[!] Valor invalido; comunicacao definida como Falha (0).{Colors.ENDC}")
            com = 0

        # -- Calcula o status operacional usando funcao auxiliar --
        status = calcular_status_operacional(temp, energia, com)

        # -- Atualiza dicionario global --
        dados_atuais["temperatura"]        = temp
        dados_atuais["energia"]            = energia
        dados_atuais["comunicacao"]        = com
        dados_atuais["status_operacional"] = status

        # -- Monta registro e insere no vetor historico (append) --
        timestamp = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        historico.append({
            "timestamp"   : timestamp,
            "temperatura" : temp,
            "energia"     : energia,
            "comunicacao" : com,
            "status"      : status
        })

        animar_carregamento("\n  Salvando nos registros da missao")
        print(f"  {Colors.OKGREEN}Leitura registrada com sucesso!{Colors.ENDC}")
        cor_s = cor_para_status(status)
        print(f"  Status calculado: {cor_s}{Colors.BOLD}{status}{Colors.ENDC}")

    except ValueError:
        print(f"\n  {Colors.FAIL}[ERRO] Entrada invalida. Use apenas numeros.{Colors.ENDC}")

    input(f"\n  Pressione Enter para voltar ao menu...")


# ==============================================================================
# FUNCIONALIDADE 2 -- SIMULACAO CONTINUA DOS SENSORES (bonus)
# ==============================================================================
def simulacao_continua() -> None:
    """
    Gera dados aleatorios em laco infinito (while True) simulando sensores
    reais. Aplica verificacoes automaticas a cada ciclo.

    Uso de: while True, random, time.sleep, historico.append, if/elif/else.
    Pressione Ctrl+C para interromper.
    """
    imprimir_cabecalho("  [2] SIMULACAO CONTINUA DE SENSORES")
    print(f"  {Colors.WARNING}Sensores ativos. Pressione Ctrl+C para parar.{Colors.ENDC}\n")
    time.sleep(1)

    ciclo = 0
    try:
        while True:          # Laco de repeticao -- executa ate Ctrl+C
            ciclo += 1

            # -- Geracao de dados aleatorios realistas --
            temp    = round(random.uniform(-15.0, 105.0), 1)
            energia = round(random.uniform(5.0,   100.0), 1)
            com     = 1 if random.random() > 0.08 else 0   # 92% chance OK
            status  = calcular_status_operacional(temp, energia, com)

            # -- Atualizar estado global --
            dados_atuais["temperatura"]        = temp
            dados_atuais["energia"]            = energia
            dados_atuais["comunicacao"]        = com
            dados_atuais["status_operacional"] = status

            # -- Armazenar no historico (vetor) --
            timestamp = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            historico.append({
                "timestamp"   : timestamp,
                "temperatura" : temp,
                "energia"     : energia,
                "comunicacao" : com,
                "status"      : status
            })

            # -- Exibir leitura no terminal com cores ANSI --
            cor_s    = cor_para_status(status)
            ts_disp  = datetime.datetime.now().strftime("%H:%M:%S")
            com_txt  = "OK" if com == 1 else "FALHA"

            print(
                f"  {Colors.DIM}[{ts_disp}] #{ciclo:04d}{Colors.ENDC}  "
                f"Temp: {temp:>6.1f}C  "
                f"Energia: {energia:>5.1f}%  "
                f"Com: {com_txt:<6}  "
                f"-> {cor_s}{Colors.BOLD}{status}{Colors.ENDC}"
            )

            # -- Alertas imediatos (estruturas condicionais) --
            if temp > LIMITE_TEMP_ALTA:
                print(f"      {Colors.FAIL}>> SUPERAQUECIMENTO detectado!{Colors.ENDC}")
            if energia < LIMITE_ENERGIA_BAIXA:
                print(f"      {Colors.WARNING}>> ENERGIA CRITICA -- modo economia!{Colors.ENDC}")
            if com == 0:
                print(f"      {Colors.FAIL}>> FALHA DE COMUNICACAO!{Colors.ENDC}")

            time.sleep(2)   # Intervalo entre leituras

    except KeyboardInterrupt:
        print(f"\n\n  {Colors.OKCYAN}Simulacao encerrada. {ciclo} ciclo(s) registrado(s).{Colors.ENDC}")

    input(f"\n  Pressione Enter para voltar ao menu...")


# ==============================================================================
# FUNCIONALIDADE 3 -- VISUALIZAR STATUS ATUAL
# ==============================================================================
def visualizar_status() -> None:
    """
    Exibe um painel com os dados mais recentes armazenados em dados_atuais.
    Usa estruturas condicionais para colorir os valores conforme a situacao.
    """
    imprimir_cabecalho("  [3] STATUS ATUAL DA MISSAO")

    if dados_atuais["temperatura"] is None:
        print(f"  {Colors.WARNING}Nenhum dado registrado ainda.")
        print(f"  Use a opcao 1 (Inserir Dados) ou 2 (Simulacao).{Colors.ENDC}")
    else:
        temp   = dados_atuais["temperatura"]
        energia = dados_atuais["energia"]
        com    = dados_atuais["comunicacao"]
        status = dados_atuais["status_operacional"]

        # Cor condicional para temperatura
        cor_temp   = Colors.FAIL    if temp > LIMITE_TEMP_ALTA    else Colors.OKGREEN
        # Cor condicional para energia
        cor_energia = Colors.FAIL   if energia < LIMITE_ENERGIA_BAIXA else Colors.OKGREEN
        # Cor e texto condicional para comunicacao
        cor_com    = Colors.OKGREEN if com == 1 else Colors.FAIL
        texto_com  = "Operante (1)" if com == 1 else "Falha (0)"

        print(f"  {SEP2}")
        print(f"  {'Sensor':<30} {'Valor':<15} Situacao")
        print(f"  {SEP2}")

        sit_temp = "ALERTA!" if temp > LIMITE_TEMP_ALTA else "Normal"
        print(f"  {'Temperatura da Nave':<30} "
              f"{cor_temp}{temp:.1f} C{Colors.ENDC:<16} "
              f"{cor_temp}{sit_temp}{Colors.ENDC}")

        sit_en = "CRITICO!" if energia < LIMITE_ENERGIA_BAIXA else "Adequado"
        print(f"  {'Nivel de Energia':<30} "
              f"{cor_energia}{energia:.1f} %{Colors.ENDC:<15} "
              f"{cor_energia}{sit_en}{Colors.ENDC}")

        print(f"  {'Status de Comunicacao':<30} "
              f"{cor_com}{texto_com}{Colors.ENDC}")

        print(f"  {SEP2}")
        cor_s = cor_para_status(status)
        print(f"\n  Status Operacional da Missao: {cor_s}{Colors.BOLD}{status}{Colors.ENDC}")

    input(f"\n  Pressione Enter para voltar ao menu...")


# ==============================================================================
# FUNCIONALIDADE 4 -- EXECUTAR ANALISE (Verificacao Automatica)
# ==============================================================================
def executar_analise() -> None:
    """
    Aplica as regras de verificacao automatica definidas no enunciado:
      - Temperatura > 80   -> Alerta de superaquecimento
      - Energia < 20       -> Economia de energia
      - Comunicacao == 0   -> Falha de comunicacao

    Emite um diagnostico final com base no numero de alertas ativos.
    Estruturas: if/elif/else em cadeia, contador inteiro.
    """
    imprimir_cabecalho("  [4] ANALISE AUTOMATICA DE CONDICOES")

    if dados_atuais["temperatura"] is None:
        print(f"  {Colors.WARNING}Sem dados para analisar. Insira dados primeiro (Opcao 1).{Colors.ENDC}")
        input(f"\n  Pressione Enter para voltar ao menu...")
        return

    animar_carregamento("  Executando varredura dos sensores")
    print()

    alertas = 0   # Contador -- estrutura de dado inteiro simples

    # ----------------------------------------------------------------
    # Regra 1: Temperatura > 80 (Alerta de superaquecimento)
    # ----------------------------------------------------------------
    print(f"  {Colors.BOLD}[1] Temperatura ({dados_atuais['temperatura']:.1f} C){Colors.ENDC}")
    if dados_atuais["temperatura"] > LIMITE_TEMP_ALTA:
        print(f"      {Colors.FAIL}ALERTA DE SUPERAQUECIMENTO!{Colors.ENDC}")
        print(f"      Temperatura acima de {LIMITE_TEMP_ALTA}C. Acionar sistema de resfriamento.")
        alertas += 1
    else:
        print(f"      {Colors.OKGREEN}Temperatura dentro dos limites nominais.{Colors.ENDC}")

    print()

    # ----------------------------------------------------------------
    # Regra 2: Energia < 20 (Economia de energia)
    # ----------------------------------------------------------------
    print(f"  {Colors.BOLD}[2] Energia ({dados_atuais['energia']:.1f}%){Colors.ENDC}")
    if dados_atuais["energia"] < LIMITE_ENERGIA_BAIXA:
        print(f"      {Colors.WARNING}MODO ECONOMIA DE ENERGIA ATIVADO!{Colors.ENDC}")
        print(f"      Nivel abaixo de {LIMITE_ENERGIA_BAIXA}%. Desligar sistemas nao essenciais.")
        alertas += 1
    else:
        print(f"      {Colors.OKGREEN}Reservas de energia em nivel adequado.{Colors.ENDC}")

    print()

    # ----------------------------------------------------------------
    # Regra 3: Comunicacao == 0 (Falha de comunicacao)
    # ----------------------------------------------------------------
    print(f"  {Colors.BOLD}[3] Comunicacao ({dados_atuais['comunicacao']}){Colors.ENDC}")
    if dados_atuais["comunicacao"] == 0:
        print(f"      {Colors.FAIL}FALHA DE COMUNICACAO DETECTADA!{Colors.ENDC}")
        print(f"      Sem link com centro de controle. Iniciar protocolo de emergencia.")
        alertas += 1
    else:
        print(f"      {Colors.OKGREEN}Link de comunicacao estavel.{Colors.ENDC}")

    print(f"\n  {SEP}")

    # ----------------------------------------------------------------
    # Diagnostico Final (estrutura condicional baseada no contador)
    # ----------------------------------------------------------------
    if alertas == 0:
        print(f"  {Colors.OKGREEN}{Colors.BOLD}DIAGNOSTICO: MISSAO NOMINAL -- Nenhum alerta ativo.{Colors.ENDC}")
    elif alertas == 1:
        print(f"  {Colors.WARNING}{Colors.BOLD}DIAGNOSTICO: ATENCAO -- {alertas} alerta ativo. Monitorar.{Colors.ENDC}")
    else:
        print(f"  {Colors.FAIL}{Colors.BOLD}DIAGNOSTICO: EMERGENCIA -- {alertas} alertas simultaneos!{Colors.ENDC}")

    input(f"\n  Pressione Enter para voltar ao menu...")


# ==============================================================================
# FUNCIONALIDADE 5 -- HISTORICO DAS LEITURAS
# ==============================================================================
def ver_historico() -> None:
    """
    Percorre o vetor 'historico' com um laco for e exibe cada registro
    formatado em uma tabela no terminal.

    Estruturas: lista (vetor), for, if/else.
    """
    imprimir_cabecalho("  [5] HISTORICO DAS LEITURAS")

    if not historico:
        print(f"  {Colors.WARNING}Historico vazio. Nenhuma leitura registrada nesta sessao.{Colors.ENDC}")
    else:
        total = len(historico)
        registros_exibidos = historico[-20:]   # Ate ultimas 20 leituras

        print(f"  Total de leituras nesta sessao: {Colors.BOLD}{total}{Colors.ENDC}")
        print(f"  Exibindo as ultimas {len(registros_exibidos)}:\n")
        print(f"  {SEP2}")
        print(f"  {'Data/Hora':<22} {'Temp(C)':<10} {'Energia%':<10} {'Com.':<8} Status")
        print(f"  {SEP2}")

        # Laco de repeticao (for) percorrendo o vetor historico
        for reg in registros_exibidos:
            com_txt = "OK" if reg["comunicacao"] == 1 else "FALHA"
            cor_s   = cor_para_status(reg["status"])
            # Pega so a primeira palavra do status (NOMINAL, ATENCAO ou EMERGENCIA)
            status_curto = reg["status"].split(" ")[0]
            print(
                f"  {reg['timestamp']:<22}"
                f"{reg['temperatura']:<10.1f}"
                f"{reg['energia']:<10.1f}"
                f"{com_txt:<8}"
                f"{cor_s}{status_curto}{Colors.ENDC}"
            )

        print(f"  {SEP2}")

    input(f"\n  Pressione Enter para voltar ao menu...")


# ==============================================================================
# MENU PRINCIPAL -- Laco de repeticao central do sistema
# ==============================================================================
def menu_principal() -> None:
    """
    Exibe o menu interativo e direciona para as funcoes correspondentes.
    Utiliza laco while + estrutura condicional if/elif/else.
    """
    while True:
        limpar_tela()

        # -- Cabecalho do sistema --
        print(f"{Colors.OKBLUE}{Colors.BOLD}")
        print(f"  {SEP}")
        print(f"  {'SISTEMA DE MONITORAMENTO DE MISSAO ESPACIAL':^58}")
        print(f"  {'[ Versao Operacional  1.0 ]':^58}")
        print(f"  {SEP}")
        print(f"{Colors.ENDC}")

        # -- Status rapido no topo do menu --
        st    = dados_atuais["status_operacional"]
        cor_s = cor_para_status(st)
        print(f"  Status da Missao: {cor_s}{Colors.BOLD}{st}{Colors.ENDC}\n")

        # -- Opcoes do menu (conforme enunciado) --
        print(f"  {SEP2}")
        print(f"  {Colors.BOLD}  MENU PRINCIPAL{Colors.ENDC}")
        print(f"  {SEP2}")
        print(f"    1. Inserir dados dos sensores")
        print(f"    2. Simulacao continua dos sensores  [Bonus]")
        print(f"    3. Visualizar status atual")
        print(f"    4. Executar analise diagnostica")
        print(f"    5. Historico das leituras")
        print(f"    6. Encerrar sistema")
        print(f"  {SEP2}\n")

        escolha = input(f"  {Colors.BOLD}Selecione a opcao (1-6): {Colors.ENDC}").strip()

        # Estrutura condicional (if / elif / else) para desvio de fluxo
        if escolha == '1':
            inserir_dados()
        elif escolha == '2':
            simulacao_continua()
        elif escolha == '3':
            visualizar_status()
        elif escolha == '4':
            executar_analise()
        elif escolha == '5':
            ver_historico()
        elif escolha == '6':
            limpar_tela()
            animar_texto(
                f"{Colors.OKCYAN}  Iniciando sequencia de desligamento...{Colors.ENDC}",
                0.04
            )
            time.sleep(0.8)
            print(f"\n  {Colors.OKGREEN}{Colors.BOLD}Sistema encerrado com sucesso. Cambio desligo.{Colors.ENDC}\n")
            sys.exit(0)
        else:
            print(f"\n  {Colors.FAIL}[!] Opcao invalida. Digite um numero de 1 a 6.{Colors.ENDC}")
            time.sleep(1.5)


# ==============================================================================
# PONTO DE ENTRADA
# ==============================================================================
if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print(f"\n\n  {Colors.OKGREEN}Encerramento forcado. Finalizando com seguranca...{Colors.ENDC}\n")
        sys.exit(0)
