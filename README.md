# Gerador de Senhas com Interface Gráfica (Python + CustomTkinter)

Este projeto é um aplicativo simples de geração de senhas seguras, desenvolvido em Python utilizando a biblioteca **CustomTkinter** para criar uma interface gráfica moderna e intuitiva.

## Funcionalidades

- **Geração de senhas aleatórias:** O aplicativo permite criar senhas utilizando letras maiúsculas, minúsculas, números e símbolos especiais, garantindo alta segurança.
- **Escolha do tamanho da senha:** O usuário pode escolher a quantidade de caracteres da senha (de 4 a 25) através de um menu suspenso.
- **Interface amigável:** Todos os controles são exibidos em uma janela compacta e fácil de usar.
- **Cópia rápida para área de transferência:** Um botão dedicado copia a senha gerada diretamente para o clipboard do sistema, facilitando o uso imediato.
- **Feedback visual:** Mensagens informam se a senha foi copiada com sucesso ou se não há senha para copiar.

## Tecnologias Utilizadas

- **Python:** Linguagem principal do projeto.
- **CustomTkinter:** Biblioteca para interfaces gráficas com visual moderno e temas adaptáveis.
- **secrets:** Biblioteca padrão do Python para geração de dados criptograficamente seguros.
- **string:** Utilizada para manipulação de conjuntos de caracteres.

## Como Funciona

1. O usuário escolhe o tamanho da senha desejada.
2. Ao clicar em "Gerar Senha", o programa cria uma senha aleatória com o comprimento escolhido e exibe na interface.
3. O botão "Copiar Senha" transfere o conteúdo gerado para a área de transferência do sistema.
4. O programa exibe mensagens informativas conforme as ações do usuário.

## Exemplos de Uso

Ideal para quem precisa gerar senhas fortes e seguras de forma rápida, seja para contas online, sistemas, aplicativos ou qualquer outro cenário que exija proteção de dados.

## Requisitos

- Python 3.x
- Biblioteca `customtkinter` instalada (`pip install customtkinter`)

## Execução

Basta executar o arquivo principal do projeto. A interface será aberta automaticamente, pronta para uso.

---
**Nota:** Este projeto pode ser facilmente adaptado para incluir outras funcionalidades, como critérios personalizados de senha ou integração com gerenciadores de senhas.
