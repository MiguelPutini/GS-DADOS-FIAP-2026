# 🚀 Sistema de Monitoramento de Missão Espacial

> **Disciplina:** Programação Aplicada ao Monitoramento de Missão Espacial  
> **Linguagem:** Python 3.x  
> **Arquivo principal:** `mission_monitor.py`

---

## 📋 Entregável 1 — Código-Fonte

O arquivo [`mission_monitor.py`](./mission_monitor.py) contém o sistema completo. Para executar:

```bash
python mission_monitor.py
```

> Nenhuma instalação adicional é necessária. O projeto usa apenas bibliotecas nativas do Python: `os`, `sys`, `time`, `random` e `datetime`.

---

## 🗺️ Entregável 2 — Fluxograma do Sistema

O diagrama abaixo representa o fluxo completo de execução do programa, desde a inicialização até o encerramento:

```mermaid
flowchart TD
    A([▶ INÍCIO]) --> B[Inicializar variáveis globais\ndados_atuais e histórico]
    B --> C

    subgraph LOOP ["🔁 Loop Principal — while True"]
        C[Exibir Menu Principal\ncom status da missão] --> D{Leitura da opção\ndo usuário}

        D -->|1| E["inserir_dados()"]
        D -->|2| F["simulacao_continua()"]
        D -->|3| G["visualizar_status()"]
        D -->|4| H["executar_analise()"]
        D -->|5| I["ver_historico()"]
        D -->|6| J["Encerrar sistema"]
        D -->|Inválido| K[Exibir mensagem\nde erro] --> C
    end

    subgraph INS ["📥 Opção 1 — Inserir Dados"]
        E --> E1[Ler: temperatura\nenergia, comunicação]
        E1 --> E2[Validar e ajustar valores]
        E2 --> E3["calcular_status_operacional()"]
        E3 --> E4[Salvar em dados_atuais\nAdicionar ao vetor histórico]
        E4 --> C
    end

    subgraph SIM ["🤖 Opção 2 — Simulação Contínua"]
        F --> F1["🔄 while True — Loop de sensores"]
        F1 --> F2[Gerar dados aleatórios]
        F2 --> F3["calcular_status_operacional()"]
        F3 --> F4[Exibir leitura no terminal\ncom cores ANSI]
        F4 --> F5{Ctrl+C?}
        F5 -->|Não| F6["time.sleep(2)"] --> F1
        F5 -->|Sim| C
    end

    subgraph ANAL ["🔬 Opção 4 — Executar Análise"]
        H --> H1{Temp > 80°C?}
        H1 -->|Sim| H2["⚠ ALERTA: Superaquecimento"]
        H1 -->|Não| H3{Energia < 20%?}
        H2 --> H3
        H3 -->|Sim| H4["⚠ AVISO: Economia de energia"]
        H3 -->|Não| H5{Comunicação == 0?}
        H4 --> H5
        H5 -->|Sim| H6["⚠ ALERTA: Falha de comunicação"]
        H5 -->|Não| H7[Contar alertas totais]
        H6 --> H7
        H7 --> H8{Nº de Alertas?}
        H8 -->|0| H9["✓ DIAGNÓSTICO: NOMINAL"]
        H8 -->|1| H10["⚠ DIAGNÓSTICO: ATENÇÃO"]
        H8 -->|≥2| H11["✗ DIAGNÓSTICO: EMERGÊNCIA"]
        H9 & H10 & H11 --> C
    end

    subgraph HIST ["📜 Opção 5 — Histórico"]
        I --> I1["for reg in histórico"]
        I1 --> I2[Exibir cada linha\nda tabela formatada]
        I2 --> C
    end

    J --> Z([⏹ FIM])
```

---

## 🧠 Entregável 3 — Explicação da Lógica Utilizada

### Arquitetura Geral

O sistema é organizado em **funções independentes**, cada uma responsável por uma tela/funcionalidade. O fluxo é controlado pelo laço `while True` da função `menu_principal()`, que fica ativo até o usuário escolher a opção 6.

---

### Estruturas de Dados Utilizadas

| Estrutura | Nome no código | Para que serve |
|---|---|---|
| **Dicionário** | `dados_atuais` | Armazena a leitura mais recente dos 3 sensores + status operacional, com acesso por chave nomeada |
| **Lista (Vetor)** | `historico` | Registra todas as leituras feitas na sessão. Cresce dinamicamente a cada `historico.append(...)` |
| **Inteiro** | `alertas` | Contador simples usado na análise para acumular quantos alertas estão ativos simultaneamente |
| **Constantes** | `LIMITE_TEMP_ALTA`, `LIMITE_ENERGIA_BAIXA` | Valores de referência centralizados para facilitar manutenção |
| **Classe** | `Colors` | Agrupa os códigos ANSI como atributos de classe, organizando as cores de forma reutilizável |

---

### Estruturas de Controle

#### 🔁 Laços de Repetição

```python
# 1. while True — mantém o menu em execução até o usuário sair
while True:
    # exibe menu, lê opção, chama função
    ...

# 2. while True — simulação contínua dos sensores (Ctrl+C para parar)
while True:
    temp = round(random.uniform(-15.0, 105.0), 1)
    ...
    time.sleep(2)

# 3. for — percorre o vetor histórico para exibir cada registro
for reg in historico[-20:]:
    print(reg["timestamp"], reg["temperatura"], ...)

# 4. for — animação de texto caractere por caractere
for char in texto:
    print(char, end='', flush=True)
    time.sleep(delay)
```

#### 🔀 Estruturas Condicionais

```python
# Regras de verificação automática (enunciado — tabela de condições)
if dados_atuais["temperatura"] > LIMITE_TEMP_ALTA:       # > 80
    print("ALERTA DE SUPERAQUECIMENTO")
    alertas += 1

if dados_atuais["energia"] < LIMITE_ENERGIA_BAIXA:       # < 20
    print("MODO ECONOMIA DE ENERGIA")
    alertas += 1

if dados_atuais["comunicacao"] == 0:                     # == 0
    print("FALHA DE COMUNICAÇÃO")
    alertas += 1

# Diagnóstico final baseado no contador de alertas
if alertas == 0:
    status = "NOMINAL [OK]"
elif alertas == 1:
    status = "ATENCAO [!]"
else:
    status = "EMERGENCIA [!!!]"
```

#### 🧩 Funções Utilizadas

| Função | Responsabilidade |
|---|---|
| `menu_principal()` | Loop central, lê opção e chama as demais funções |
| `inserir_dados()` | Coleta dados do usuário, valida e salva no dicionário e vetor |
| `simulacao_continua()` | Gera dados aleatórios em loop com alertas em tempo real |
| `visualizar_status()` | Lê `dados_atuais` e exibe painel formatado com cores |
| `executar_analise()` | Aplica as 3 regras do enunciado e emite diagnóstico |
| `ver_historico()` | Itera sobre `historico` com `for` e exibe tabela |
| `calcular_status_operacional()` | Função pura: recebe 3 valores, retorna string de status |
| `cor_para_status()` | Retorna cor ANSI conforme a gravidade do status |
| `limpar_tela()` | Chama `cls` (Windows) ou `clear` (Unix) |
| `animar_texto()` | Efeito máquina de escrever (bônus) |
| `animar_carregamento()` | Barra de progresso animada com pontos (bônus) |
| `imprimir_cabecalho()` | Imprime cabeçalho padronizado em todas as telas |

---

### Bônus Implementados

- ✅ **Cores no terminal** via códigos ANSI (verde = OK, amarelo = atenção, vermelho = alerta)
- ✅ **Animações simples**: efeito máquina de escrever e barra de loading
- ✅ **Simulação contínua**: sensores gerando dados aleatórios a cada 2 segundos em tempo real
- ✅ **Status da missão** exibido no topo do menu principal em tempo real

---

## 🎬 Entregável 4 — Demonstração Prática do Sistema

### Passo a Passo para a Apresentação

#### 1. Executar o sistema
```bash
cd c:\Users\labsfiap\Desktop\gs2
python mission_monitor.py
```
O menu principal aparece com o **status da missão** no topo (inicialmente "AGUARDANDO DADOS").

---

#### 2. Demonstrar Opção 1 — Inserir Dados (Cenário Normal)
Inserir valores dentro dos limites:
```
Temperatura: 45
Energia: 65
Comunicação: 1
```
**Resultado esperado:** Status `NOMINAL [OK]` exibido em verde.

---

#### 3. Executar a Opção 4 — Análise (Missão Normal)
Mostrar que as 3 verificações passam com sucesso e o diagnóstico final é **NOMINAL**.

---

#### 4. Demonstrar Opção 1 novamente — Cenário de Emergência
Inserir valores críticos para acionar múltiplos alertas:
```
Temperatura: 95   ← acima de 80 → SUPERAQUECIMENTO
Energia: 10       ← abaixo de 20 → ECONOMIA DE ENERGIA
Comunicação: 0    ← igual a 0  → FALHA DE COMUNICAÇÃO
```
**Resultado esperado:** Status `EMERGENCIA [!!!]` em vermelho no topo do menu.

---

#### 5. Executar Opção 4 — Análise (Emergência)
Mostrar os 3 alertas ativos e o diagnóstico **EMERGÊNCIA** em vermelho.

---

#### 6. Executar Opção 2 — Simulação Contínua
Deixar rodar por ~10 segundos para demonstrar leituras automáticas com alertas aparecendo em tempo real. Pressionar **Ctrl+C** para voltar ao menu.

---

#### 7. Executar Opção 5 — Histórico
Mostrar a tabela com todas as leituras acumuladas (manuais + simulação), demonstrando que o **vetor histórico** cresce corretamente.

---

#### 8. Encerrar — Opção 6
Mostrar a animação de desligamento.

---

### Tabela de Condições para Demonstração

| Cenário | Temperatura | Energia | Comunicação | Status Esperado |
|---|---|---|---|---|
| Normal | 45°C | 70% | 1 (OK) | `NOMINAL [OK]` (verde) |
| Parcial | 90°C | 60% | 1 (OK) | `ATENCAO [!]` (amarelo) |
| Crítico | 95°C | 10% | 0 (Falha) | `EMERGENCIA [!!!]` (vermelho) |
| Frio | -10°C | 80% | 1 (OK) | `NOMINAL [OK]` (verde) |
