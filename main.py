import requests

def exercicio1():
    """Consulta um CEP em formato XML"""
    url = 'https://viacep.com.br/ws/'
    cep = '30140071'
    formato = '/xml/'
    r = requests.get(url + cep + formato)

    if r.status_code == 200:
        print("📌 Resultado em XML:\n", r.text)
    else:
        print("❌ Nao houve sucesso na requisicao.")


def exercicio2():
    """Consulta 5 CEPs sequenciais em formato XML"""
    url = "https://viacep.com.br/ws/"
    formato = "/xml/"
    cep_inicial = 30140071

    for i in range(5):
        cep = str(cep_inicial + i)
        r = requests.get(url + cep + formato)
        if r.status_code == 200:
            print(f"\n📌 Resultado para CEP {cep}:")
            print(r.text)
        else:
            print(f"❌ Erro na requisicao do CEP {cep}")


def exercicio3():
    """Consulta por endereço (nome da rua)"""
    url = "https://viacep.com.br/ws/MG/Belo Horizonte/Rua dos Aimores/json/"
    r = requests.get(url)

    if r.status_code == 200:
        resultados = r.json()
        print("📌 Resultados encontrados:\n")
        for item in resultados:
            print(item)
            print()
    else:
        print("❌ Nao houve sucesso na requisicao.")


def exercicio4():
    """Acessa URL inválida e mostra código de retorno + texto"""
    url = "https://viacep.com.br/abc/"
    r = requests.get(url)

    print("📌 Código de retorno:", r.status_code)
    print("\n📌 Texto da resposta:\n", r.text)


def exercicio5():
    """Consulta no Google e salva em arquivo"""
    r = requests.get('http://www.google.com/search', params={'q': 'elson de abreu'})

    if r.status_code == 200:
        with open("resultado_google.html", "w", encoding="utf-8") as f:
            f.write(r.text)
        print("✅ Resultado salvo em 'resultado_google.html'")
    else:
        print("❌ Nao houve sucesso na requisicao.")


# ---------------- MENU ---------------- #
def main():
    while True:
        print("\n=== MENU EXERCÍCIOS ===")
        print("1 - Consulta CEP em XML")
        print("2 - Consulta 5 CEPs sequenciais")
        print("3 - Consulta por endereço")
        print("4 - Acessar URL inválida")
        print("5 - Salvar resultado em arquivo")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            exercicio1()
        elif opcao == "2":
            exercicio2()
        elif opcao == "3":
            exercicio3()
        elif opcao == "4":
            exercicio4()
        elif opcao == "5":
            exercicio5()
        elif opcao == "0":
            print("Saindo... 👋")
            break
        else:
            print("❌ Opcao inválida, tente novamente.")


if __name__ == "__main__":
    main()
