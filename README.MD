# 🎙️ TEXTO-FALADO - by Paulo Neto

O **TEXTO-FALADO** é uma aplicação desktop moderna desenvolvida em
Python para converter arquivos de texto (`.txt`) em áudio de alta
qualidade (`.mp3`). Utilizando síntese de voz neural avançada, o sistema
garante uma locução natural e profissional.

------------------------------------------------------------------------

## 🚀 Funcionalidades

-   **Interface Moderna:** Desenvolvida com `CustomTkinter` para uma
    experiência de usuário limpa e elegante.\
-   **Vozes Neurais:** Integração com vozes de alta fidelidade
    (Microsoft Edge TTS).\
-   **Organização Automática:**
    -   Renomeia arquivos sequencialmente (ex: `01 - Audio...`,
        `02 - Audio...`).\
    -   Adiciona data e hora formatada ao nome do arquivo.\
-   **Abertura Automática:** Após a geração, o sistema abre a pasta de
    destino e destaca o arquivo recém-criado.\
-   **Resiliência:** Sistema de *fallback* que utiliza uma voz de
    reserva caso ocorra falha na conexão com a voz principal.

------------------------------------------------------------------------

## 🛠️ Tecnologias Utilizadas

-   **Python 3.x**\
-   **CustomTkinter:** Interface gráfica (UI).\
-   **Edge-TTS:** Motor de síntese de voz.\
-   **Pillow (PIL):** Manipulação de imagens e logotipos.\
-   **Asyncio/Threading:** Processamento em segundo plano para evitar
    travamentos da interface.

------------------------------------------------------------------------

## 📋 Pré-requisitos

Antes de rodar o projeto, instale as dependências:

``` bash
pip install customtkinter pillow edge-tts
```

------------------------------------------------------------------------

## 📂 Estrutura do Projeto

Para o funcionamento correto dos ícones e logotipos, mantenha a seguinte
estrutura:

    /
    ├── main.py              # Código principal do sistema
    ├── img/                 # Pasta contendo os recursos visuais
    │   ├── logo.png         # Logotipo principal exibido na interface
    │   └── icone.ico        # Ícone da barra de título e tarefas
    └── audios_gerados/      # Pasta criada automaticamente para salvar os MP3

------------------------------------------------------------------------

## 📖 Como Usar

1.  **Carregar Texto:** Clique em `Selecionar Arquivo.txt` para importar
    seu roteiro.\
2.  **Configurar Voz:** Escolha entre as vozes feminina ou masculina no
    menu suspenso.\
3.  **Gerar Áudio:** Clique no botão `Gerar .mp3`.
    -   O botão mudará para **CANCELAR** caso queira interromper o
        processo.\
4.  **Conclusão:** Assim que o áudio for processado, a pasta de saída
    será aberta automaticamente com o arquivo selecionado.

------------------------------------------------------------------------

## 👨‍💻 Créditos

Desenvolvido por **Paulo Neto**.

Este projeto utiliza os serviços de rede da Microsoft para a geração de
vozes neurais, portanto, é necessária uma conexão estável com a
internet.
