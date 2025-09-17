# Exercícios com API ViaCEP e Requests (Python)

Este repositório contém soluções em Python para uma série de exercícios utilizando a biblioteca `requests` e a API do [ViaCEP](https://viacep.com.br/).  
Os exercícios envolvem requisições **GET**, retorno em **XML/JSON**, consulta de **CEPs sequenciais**, busca por **endereço** e manipulação de respostas.

---

## 🚀 Tecnologias utilizadas
- Python 3
- Biblioteca `requests`

Instale a dependência com:
```bash
pip install requests
```

---

## 📌 Exercícios

### ✅ Exercício 1
Consultar um CEP no ViaCEP e exibir o resultado em **XML**.

### ✅ Exercício 2
Consultar **5 CEPs sequenciais** em XML utilizando uma estrutura de repetição.

Exemplo de CEPs:
```
30140071, 30140072, 30140073, 30140074, 30140075
```

### ✅ Exercício 3
Consultar a API do ViaCEP informando um **endereço (UF, cidade e logradouro)** em vez de um CEP.  
Exemplo:
```
https://viacep.com.br/ws/MG/Belo Horizonte/Rua dos Aimores/json/
```

### ✅ Exercício 4
Acessar uma URL **inválida** (`https://viacep.com.br/abc/`) e exibir o **código de retorno HTTP** e o **texto da resposta**.

### ✅ Exercício 5
Realizar uma requisição ao Google e **salvar o resultado em arquivo HTML**.

---

## 📂 Estrutura do Projeto
```
📦 projeto-via-cep
 ┣ 📜 main.py         # Código principal com menu de opções
 ┣ 📜 resultado_google.html  # Arquivo gerado no exercício 5
 ┗ 📜 README.md       # Documentação do projeto
```

---

## ▶️ Como executar
1. Clone este repositório:
   ```bash
   git clone https://github.com/seu-usuario/projeto-via-cep.git
   cd projeto-via-cep
   ```

2. Execute o código:
   ```bash
   python main.py
   ```

3. Escolha a opção desejada no **menu interativo**:
   ```
   === MENU EXERCÍCIOS ===
   1 - Consulta CEP em XML
   2 - Consulta 5 CEPs sequenciais
   3 - Consulta por endereço
   4 - Acessar URL inválida
   5 - Salvar resultado em arquivo
   0 - Sair
   ```

---

## 📸 Demonstração
Exemplo de saída para consulta de CEP:
```
📌 Resultado em XML:
<xml>
  <cep>30140-071</cep>
  <logradouro>Avenida Afonso Pena</logradouro>
  <bairro>Centro</bairro>
  <localidade>Belo Horizonte</localidade>
  <uf>MG</uf>
</xml>
```

---

## ✨ Autor
Projeto desenvolvido como prática de consumo de APIs em Python.  
