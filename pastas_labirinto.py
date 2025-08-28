import os

iteracao_interface = 0

def criar_pastas(caminho_pasta, quantidade_total, profundidade):
  global iteracao_interface
  try:
    profundidade += 1
    for pasta in range(0,10):
      iteracao_interface += 1
      caminho_pasta_corrigido = os.path.join(caminho_pasta, str(pasta))
      if profundidade < quantidade_total:
        criar_pastas(caminho_pasta_corrigido, quantidade_total, profundidade)
      else:
        print(f"[{(str(iteracao_interface)).zfill(quantidade_total + 1)}/{(str(1) * quantidade_total) + str(0)}]", flush=True)
        os.makedirs(caminho_pasta_corrigido)

    return [0, "Pastas criadas com sucesso!"]
  
  except Exception as erro:
    return [1, erro]
                        
if __name__ == "__main__":
  input("Aperte enter para iniciar o código...")
  quantidade = input("Quantas pastas deseja criar? (Nota: Quanto maior, mais demorado o processo): ")
  
  os.system("cls")
  codigo = criar_pastas(os.path.dirname(os.path.realpath(__file__)) + "\\pastas_labirinto", int(quantidade), 0)
  
  print("\n\n")
  if codigo[0] == 0:
    print(codigo[0], "-", codigo[1])
  if codigo[0] == 1:
    print(codigo[0], "-", codigo[1])
      
  print("Obrigado por utilizar meu código! :)")
  input("Pressione Enter para sair...")