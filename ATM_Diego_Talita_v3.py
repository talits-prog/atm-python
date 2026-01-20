#Projeto de Python criado por Talita Calaça e Diego Mayrinck
#para a UC00245 do Curso Técnico/a Especialista em Tecnologias e Programação de Sistemas de Informação

from datetime import datetime
import os
import getpass

def format_euro(valor: float) -> str:
    """Formata um número float em euros no estilo europeu (1.234,56)."""
    texto = f"{valor:,.2f}"
    return "€ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")

# ============================================================
# Constantes de configuração
# ============================================================
VALOR_MIN_LEVANTAMENTO = 10.0
PIN_MAX_TRIES = 3

# ============================================================
# VARIÁVEIS GLOBAIS
# ============================================================
saldo = 1000.00
pin_correto = "6969" #ao digitar a senha nao aparece a senha inserida no terminal
movimentos = []



# Função para limpar a consola 
def limpar_tela():
    """
    Limpa a tela do terminal de forma multiplataforma.
    """
    # Windows
    if os.name == 'nt':
        os.system('cls')
    # Linux/macOS
    else:
        os.system('clear')

# ============================================================================
# FUNÇÕES DE AUTENTICAÇÃO
# ============================================================================

def verificar_pin():
    """
    Verifica o PIN do utilizador com limite de 3 tentativas.
    Retorna True se o PIN estiver correto, False caso contrário.
    """
    tentativas_maximas = 3
    tentativas = 0
    
    limpar_tela()
    print("\n" + "="*50)
    print("   BEM-VINDO AO MULTIBANCO")
    print("="*50)
    
    while tentativas < tentativas_maximas:
        pin_inserido = getpass.getpass(f"\nInsira o seu PIN (Tentativa {tentativas + 1}/{tentativas_maximas}): ")
        
        if pin_inserido == pin_correto:
            print("\n✓ PIN correto! Acesso concedido.")
            input("\nPressione ENTER para continuar...")
            return True
        else:
            tentativas += 1
            if tentativas < tentativas_maximas:
                print(f"✗ PIN incorreto. Restam {tentativas_maximas - tentativas} tentativa(s).")
                input("\nPressione ENTER para tentar novamente...")
            else:
                print("\n✗ PIN incorreto. Número máximo de tentativas excedido.")
                print("Por razões de segurança, o sistema será encerrado.")
                input("\nPressione ENTER para sair...")
    
    return False


# ============================================================================
# FUNÇÕES DO MENU
# ============================================================================

def exibir_menu():
    """
    Exibe o menu principal do multibanco.
    """
    print("\n" + "="*50)
    print("           MENU PRINCIPAL")
    print("="*50)
    print("1. Consultar Saldo")
    print("2. Realizar Levantamento")
    print("3. Realizar Depósito")
    print("4. Realizar Transferência")
    print("5. Consultar Movimentos")
    print("6. Sair")
    print("="*50)

def obter_opcao_menu():
    """
    Obtém e valida a opção escolhida pelo utilizador.
    Retorna a opção como inteiro ou None se inválida.
    """
    try:
        opcao = int(input("\nEscolha uma opção (1-6): "))
        if 1 <= opcao <= 6:
            return opcao
        else:
            print("✗ Opção inválida. Por favor, escolha um número entre 1 e 6.")
            return None
    except ValueError:
        print("✗ Entrada inválida. Por favor, insira um número.")
        return None

# ============================================================================
# FUNÇÕES DE OPERAÇÕES BANCÁRIAS
# ============================================================================

def consultar_saldo(saldo_atual):
    """
    Exibe o saldo atual da conta formatado em euros.
    """
    while True:
        limpar_tela()
        print("\n" + "-"*50)
        print("           CONSULTA DE SALDO")
        print("-"*50)
        print(f"Saldo atual: {format_euro(saldo_atual)}")
        print("-"*50)
        
        print("\n0 - Voltar ao Menu Principal")
        print("6 - Sair do Sistema")
        try:
            opcao = int(input("Escolha uma opção: "))
            if opcao == 0:
                return saldo_atual, False  # Voltar ao menu
            elif opcao == 6:
                return saldo_atual, True   # Sair do programa
            else:
                print("✗ Opção inválida. Escolha 0 ou 6.")
                input("\nPressione ENTER para continuar...")
        except ValueError:
            print("✗ Entrada inválida. Por favor, insira um número.")
            input("\nPressione ENTER para continuar...")

def realizar_deposito(saldo_atual, movimentos):
    """
    Realiza um depósito na conta.
    """
    while True:
        limpar_tela()
        print("\n" + "-"*50)
        print("           REALIZAR DEPÓSITO")
        print("-"*50)
        print(f"Saldo atual: {format_euro(saldo_atual)}")
        
        print("\n0 - Voltar ao Menu Principal")
        print("6 - Sair do Sistema")
        valor_input = input("Insira o valor a depositar (€): ")
        
        if valor_input == "0":
            return saldo_atual, False
        elif valor_input == "6":
            return saldo_atual, True
        
        try:
            valor = float(valor_input.replace(",", "."))
            
            if valor <= 0:
                print("✗ Erro: O valor do depósito deve ser positivo.")
                input("\nPressione ENTER para continuar...")
                continue
            
            saldo_atual += valor
            
            movimento = {
                "tipo": "Depósito", "valor": valor,
                "data_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "descricao": "Depósito em numerário"
            }
            movimentos.append(movimento)
            
            # Sub-menu de sucesso
            while True:
                limpar_tela()
                print("\n✓ Depósito realizado com sucesso!")
                print(f"Valor depositado: {format_euro(valor)}")
                print(f"Novo saldo: {format_euro(saldo_atual)}")
                print("-"*50)
                print("\nDeseja realizar outro depósito?")
                print("1 - Sim")
                print("0 - Voltar ao Menu Principal")
                print("6 - Sair do Sistema")
                try:
                    opcao_final = int(input("Escolha uma opção: "))
                    if opcao_final == 1:
                        break # Sai do sub-menu, continua o loop principal
                    elif opcao_final == 0:
                        return saldo_atual, False
                    elif opcao_final == 6:
                        return saldo_atual, True
                    else:
                        print("✗ Opção inválida. Escolha 1, 0 ou 6.")
                        input("\nPressione ENTER para continuar...")
                except ValueError:
                    print("✗ Entrada inválida. Por favor, insira um número.")
                    input("\nPressione ENTER para continuar...")
            
            if opcao_final == 1:
                continue # Reinicia o loop principal para um novo depósito
            
        except ValueError:
            print("✗ Erro: Valor inválido. Por favor, insira um número válido.")
            input("\nPressione ENTER para continuar...")

def realizar_levantamento(saldo, movimentos):
    """
    Função para realizar levantamento de dinheiro.
    """
    while True:
        limpar_tela()
        print("\n" + "="*50)
        print("           LEVANTAMENTO")
        print("="*50)
        print(f"Saldo disponível: {format_euro(saldo)}")
        print("\n0 - Voltar ao menu principal")
        print("6 - Sair")
        print("-"*50)
        
        opcao = input("\nDigite o valor a levantar (ou escolha uma opção): € ")
        
        if opcao == "0": return saldo, False
        if opcao == "6": return saldo, True
        
        try:
            valor = float(opcao.replace(",", "."))
            
            if valor <= 0:
                print("\n✗ ERRO: O valor deve ser positivo!")
                input("\nPressione ENTER para continuar...")
                continue
            
            if valor < VALOR_MIN_LEVANTAMENTO:
                print(f"\n✗ ERRO: O valor mínimo de levantamento é {format_euro(VALOR_MIN_LEVANTAMENTO)}!")
                input("\nPressione ENTER para continuar...")
                continue
            
            if valor > saldo:
                print("\n✗ ERRO: Saldo insuficiente!")
                input("\nPressione ENTER para continuar...")
                continue
            
            # Sub-menu de confirmação
            while True:
                limpar_tela()
                print("\n" + "-"*50)
                print("        CONFIRMAR OPERAÇÃO")
                print(f"Levantamento de {format_euro(valor)}?")
                print("-"*50)
                print("1 - Sim (confirmar)")
                print("0 - Não (voltar)")
                print("6 - Sair")
                confirmacao = input("\nEscolha uma opção: ")
                
                if confirmacao == "1":
                    saldo -= valor
                    movimentos.append({
                        'data_hora': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'tipo': 'Levantamento', 'valor': valor,
                        'descricao': 'Levantamento em numerário'
                    })
                    
                    # Sub-menu de sucesso
                    while True:
                        limpar_tela()
                        print("\n" + "="*50)
                        print("✓ LEVANTAMENTO REALIZADO COM SUCESSO!")
                        print("="*50)
                        print(f"Valor levantado: {format_euro(valor)}")
                        print(f"Novo saldo: {format_euro(saldo)}")
                        print("\n0 - Voltar ao menu principal")
                        print("6 - Sair")
                        opcao_final = input("\nEscolha uma opção: ")
                        if opcao_final == "0": return saldo, False
                        elif opcao_final == "6": return saldo, True
                        else:
                            print("\n✗ Opção inválida! Escolha 0 ou 6.")
                            input("\nPressione ENTER para continuar...")

                elif confirmacao == "0":
                    break # Sai do sub-menu de confirmação
                elif confirmacao == "6":
                    return saldo, True
                else:
                    print("\n✗ Opção inválida! Escolha 1, 0 ou 6.")
                    input("\nPressione ENTER para continuar...")
            
            if confirmacao == "0":
                continue # Volta ao menu de levantamento
        
        except ValueError:
            print("\n✗ ERRO: Por favor, digite um valor numérico válido!")
            input("\nPressione ENTER para continuar...")

def realizar_transferencia(saldo, movimentos):
    """
    Função para realizar transferência bancária.
    """
    conta_destino = None
    while True:
        limpar_tela()
        print("\n" + "="*50)
        print("           TRANSFERÊNCIA - PASSO 1/2")
        print("="*50)
        print(f"Saldo disponível: {format_euro(saldo)}")
        print("\n0 - Voltar ao menu principal")
        print("6 - Sair")
        print("-"*50)
        
        conta_destino_input = input("\nDigite o NIF da conta de destino (9 dígitos): ")
        
        if conta_destino_input == "0": return saldo, False
        if conta_destino_input == "6": return saldo, True
        
        if not conta_destino_input.isdigit() or len(conta_destino_input) != 9:
            print("\n✗ ERRO: O NIF da conta de destino deve ter 9 dígitos numéricos!")
            input("\nPressione ENTER para continuar...")
            continue
        
        conta_destino = conta_destino_input
        break # Sai do primeiro loop para ir para o segundo

    while True:
        limpar_tela()
        print("\n" + "="*50)
        print("           TRANSFERÊNCIA - PASSO 2/2")
        print("="*50)
        print(f"De: Saldo disponível: {format_euro(saldo)}")
        print(f"Para: Conta com NIF {conta_destino}")
        print("\n0 - Voltar ao menu principal")
        print("6 - Sair")
        print("-"*50)
        valor_input = input("\nDigite o valor a transferir: € ")

        if valor_input == "0": return saldo, False
        if valor_input == "6": return saldo, True

        try:
            valor = float(valor_input.replace(",", "."))
            
            if valor <= 0:
                print("\n✗ ERRO: O valor deve ser positivo!")
                input("\nPressione ENTER para continuar...")
                continue
            
            if valor > saldo:
                print("\n✗ ERRO: Saldo insuficiente!")
                input("\nPressione ENTER para continuar...")
                continue
            
            # Sub-menu de confirmação
            while True:
                limpar_tela()
                print("\n" + "-"*50)
                print("        CONFIRMAR OPERAÇÃO")
                print(f"Transferência de {format_euro(valor)}")
                print(f"para a conta com NIF: {conta_destino}?")
                print("-"*50)
                print("1 - Sim (confirmar)")
                print("0 - Não (voltar)")
                print("6 - Sair")
                confirmacao = input("\nEscolha uma opção: ")

                if confirmacao == "1":
                    saldo -= valor
                    movimentos.append({
                        'data_hora': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'tipo': 'Transferência', 'valor': valor,
                        'descricao': f'Transferência para conta com o NIF: {conta_destino}'
                    })
                    
                    # Sub-menu de sucesso
                    while True:
                        limpar_tela()
                        print("\n" + "="*50)
                        print("✓ TRANSFERÊNCIA REALIZADA COM SUCESSO!")
                        print("="*50)
                        print(f"Valor transferido: {format_euro(valor)}")
                        print(f"Novo saldo: {format_euro(saldo)}")
                        print("\n0 - Voltar ao menu principal")
                        print("6 - Sair")
                        opcao_final = input("\nEscolha uma opção: ")

                        if opcao_final == "0": return saldo, False
                        elif opcao_final == "6": return saldo, True
                        else:
                            print("\n✗ Opção inválida! Escolha 0 ou 6.")
                            input("\nPressione ENTER para continuar...")

                elif confirmacao == "0":
                    break # Sai do sub-menu de confirmação, volta para a inserção de valor
                elif confirmacao == "6":
                    return saldo, True
                else:
                    print("\n✗ Opção inválida! Escolha 1, 0 ou 6.")
                    input("\nPressione ENTER para continuar...")
            
            if confirmacao == "0":
                continue # Volta para o passo 2 (inserir valor)

        except ValueError:
            print("\n✗ ERRO: Por favor, digite um valor numérico válido!")
            input("\nPressione ENTER para continuar...")

def consultar_movimentos(movimentos):
    """
    Função para consultar os últimos 10 movimentos da conta.
    """
    while True:
        limpar_tela()
        print("\n" + "="*50)
        print("        CONSULTA DE MOVIMENTOS")
        print("="*50)
        
        if not movimentos:
            print("\nNenhum movimento registado.")
        else:
            # Mostra os movimentos do mais recente para o mais antigo
            ultimos_movimentos = movimentos[-10:]
            print(f"\nÚltimos {len(ultimos_movimentos)} movimento(s):\n")
            
            for i, mov in enumerate(reversed(ultimos_movimentos), 1):
                print(f"{i}. Data/Hora: {mov['data_hora']}")
                print(f"   Tipo: {mov['tipo']}")
                print(f"   Valor: {format_euro(mov['valor'])}")
                print(f"   Descrição: {mov['descricao']}")
                print("-" * 40)
        
        print("\n0 - Voltar ao menu principal")
        print("6 - Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "0":
            return False
        elif opcao == "6":
            return True
        else:
            print("\n✗ Opção inválida! Escolha 0 ou 6.")
            input("\nPressione ENTER para continuar...")

# ============================================================================
# FUNÇÃO PRINCIPAL
# ============================================================================

def main():
    """
    Função principal que controla o fluxo do programa.
    """
    global saldo, movimentos
    
    if not verificar_pin():
        return
    
    sair = False
    while not sair:
        limpar_tela()
        exibir_menu()
        opcao = obter_opcao_menu()
        
        if opcao is None:
            input("\nPressione ENTER para tentar novamente...")
            continue
        
        if opcao == 1:
            saldo, sair = consultar_saldo(saldo)
        elif opcao == 2:
            saldo, sair = realizar_levantamento(saldo, movimentos)
        elif opcao == 3:
            saldo, sair = realizar_deposito(saldo, movimentos)
        elif opcao == 4:
            saldo, sair = realizar_transferencia(saldo, movimentos)
        elif opcao == 5:
            sair = consultar_movimentos(movimentos)
        elif opcao == 6:
            sair = True
    
    limpar_tela()
    print("\n" + "="*50)
    print("   Obrigado por usar o Multibanco.")
    print("   Volte sempre!")
    print("="*50 + "\n")

# ============================================================================
# EXECUÇÃO DO PROGRAMA
# ============================================================================

if __name__ == "__main__":
    main()
    