# 🔐 Sistema de Autenticação — Python e SQLite

## 📖 Sobre o projeto

Sistema de autenticação de usuários desenvolvido em Python, com armazenamento permanente em banco de dados SQLite e proteção de senhas utilizando PBKDF2, SHA-256 e salt aleatório.

O projeto foi desenvolvido com o objetivo de aplicar conhecimentos adquiridos durante meus estudos de programação e minha transição de carreira para a área de tecnologia e Inteligência Artificial.

## 🚀 Funcionalidades implementadas

- Menu interativo no terminal.
- Cadastro de novos usuários.
- Autenticação de login e senha.
- Armazenamento permanente em SQLite.
- Proteção de senhas com hash e salt.
- Validação de usuários duplicados.
- Tratamento de exceções.
- Modularização do código em funções e arquivos independentes.
- Limite de três tentativas de senha por sessão de autenticação.
- Ocultação de senhas com asteriscos durante a digitação.
- Alteração de senha com validação da senha atual.
- Limite de três tentativas durante a alteração de senha.
- Impedimento da retulização da senha atual.
- Confirmação de nova senha.
- Geração de um novo hash e salt após a alteração.
- Tratamento de erros nas transações do banco de dados.
- Centralização da geração de hashes no módulo seguranca.py.
- Reutilização de funções seguindo princípio DRY.
- Separação de responsabilidades entre os módulos.
- Validação de senhas com no mínimo oito caracteres.
- Impedimento de nomes de usuários vazios.
- Reutilização de funções de validação.
- Tratamento de entradas inválidas no menu principal.
- Tratamento de exceções com ValueError.

## 🛠️ Tecnologias utilizadas

- Python
- SQLite
- SQL
- Hashlib
- Secrets
- Git e GitHub
- Visual Studio Code

## 📂 Estrutura do projeto

- **main.py:** menu principal e integração das funcionalidades.
- **banco.py:** criação do banco de dados e cadastro de usuários.
- **consulta.py:** consulta e autenticação dos usuários.
- **.gitignore:** exclusão de arquivos locais e dados sensíveis do versionamento.

## ▶️ Como executar

Tenha o Python 3.14 ou superior instalado em seu computador.
Não é necessário instalar bibliotecas externas.

Abra o terminal na pasta do projeto e execute:

`python main.py`

O banco de dados será criado automaticamente na primeira execução. Não é necessário instalar bibliotecas externas.

## 📚 Conhecimentos aplicados

- Lógica de programação.
- Estruturas condicionais e de repetição.
- Dicionários e tuplas.
- Funções e modularização.
- Manipulação de bancos de dados relacionais.
- Consultas SQL parametrizadas.
- Tratamento de exceções.
- Fundamentos de segurança da informação.

## 📌 Próximas melhorias

- [x] Limitar tentativas de autenticação pelo SQLite.
- [x] Ocultar a senha durante a digitação.
- [x] Implementar alteração de senha.
- [ ] Implementar bloqueio persistente de usuários.
- [ ] Criar interface gráfica.
- [ ] Implementar testes automatizados.

## 👨‍💻 Autor

**Gustavo Bibiano**

Formado em Engenharia Civil, em transição de carreira para Tecnologia e Inteligência Artificial.

Projeto educacional em desenvolvimento contínuo.