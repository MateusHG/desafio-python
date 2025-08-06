saldo = 0
extrato = ""
numero_saques = 0

LIMITE_SAQUES_DIARIO = 3
LIMITE_VALOR_SAQUE = 500

menu = (
  """
******** Seja bem-vindo ! **********
  
  Digite a operação desejada:
  
  [1] - Depositar
  [2] - Sacar
  [3] - Extrato
  [4] - Sair do sistema

====================================
"""
)

while True:

  opcao = input(menu)

  if opcao == "1":
    valor_deposito = float(input("Digite o valor do depósito: "))

    if valor_deposito > 0:
      saldo = saldo + valor_deposito
      extrato = extrato + f"Depósito: R$ {valor_deposito:.2f}\n"

    else: 
      print("Operação não realizada, o valor informado é inválido!")


  elif opcao == "2":
    valor_saque = float(input("Digite o valor do saque: "))

    excedeu_saques = numero_saques >= LIMITE_SAQUES_DIARIO
    excedeu_limite = valor_saque > LIMITE_VALOR_SAQUE
    excedeu_saldo = valor_saque > saldo

    if excedeu_saques:
      print("Limite de saques diários atingidos (3)")
    
    elif excedeu_limite:
      print("Operação negada, o limite por saque é de R$ 500,00")

    elif excedeu_saldo:
      print("Saldo insuficiente")

    elif valor_saque > 0:
      saldo = saldo - valor_saque
      extrato = extrato + f"Saque: R$ {valor_saque:.2f}\n"
      numero_saques = numero_saques + 1

    else:
      print("Operação não realizada, o valor informado é inválido!")
  
  elif opcao == "3":
    print("\n ========== EXTRATO ==========")
    print ("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("================================")
  
  elif opcao == "4":
    print("Saindo do sistema...")
    break

  else: print("""Opção digitada INVÁLIDA, escolha entre:
              
  [1] - Sacar     
  [2] - Depositar           
  [3] - Extrato
  [4] - Sair do sistema.""")