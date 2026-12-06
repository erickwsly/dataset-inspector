# Dataset Inspector

Projeto desenvolvido como **projeto final do curso Python Essentials 2, da Cisco Networking Academy**.

A aplicação consiste em uma ferramenta de linha de comando para análise e validação de conjuntos de dados de imagens. O desenvolvimento teve como objetivo aplicar, na prática, os conhecimentos de programação e os conceitos de Python estudados durante o curso.

## Funcionalidades

- Análise recursiva de diretórios.
- Identificação e contagem de imagens por extensão.
- Cálculo do tamanho total dos arquivos de imagem.
- Identificação de diretórios vazios.
- Identificação de arquivos não suportados.
- Identificação de arquivos de imagem vazios.
- Geração de relatórios nos formatos TXT e JSON.
- Definição de caminhos personalizados para os relatórios.
- Testes automatizados com `unittest`.

## Tecnologias utilizadas

- Python 3.15.1
- Git
- GitHub
- Unittest
- JSON

## Estrutura do projeto

```text
dataset-inspector/
│
├── src/
│   └── dataset_inspector/
│       ├── analyzer.py
│       ├── dataset.py
│       ├── main.py
│       ├── report.py
│       └── validators.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_dataset.py
│   ├── test_main.py
│   ├── test_report.py
│   └── test_validators.py
│
├── reports/
│   └── .gitkeep
│
├── .gitignore
├── README.md
└── LICENSE
```

## Como executar

**1. Clone o repositório**

```bash
git clone URL_DO_REPOSITORIO
```

**2. Acesse a pasta do projeto**

```bash
cd dataset-inspector
```

**3. Execute a análise**

```bash
python -m src.dataset_inspector.main caminho/do/conjunto_de_dados
```

**4. Gere um relatório JSON (opcional)**

```bash
python -m src.dataset_inspector.main caminho/do/conjunto_de_dados --format json
```

## Testes automatizados

O projeto utiliza a biblioteca `unittest`, integrada ao Python, para verificar o funcionamento dos módulos e das principais funcionalidades.

Para executar os testes:

```bash
python -m unittest discover -s tests -v
```

**Resultado:** 22 testes automatizados aprovados.

## Conceitos aplicados

- Programação orientada a objetos.
- Classes, herança e polimorfismo.
- Classes abstratas.
- Iteradores e geradores.
- Tratamento de exceções.
- Manipulação de arquivos e diretórios com `pathlib`.
- Serialização de dados com JSON.
- Argumentos de linha de comando com `argparse`.
- Testes automatizados com `unittest`.

## Sobre o projeto

Desenvolvido como projeto final do curso **Python Essentials 2 — Cisco Networking Academy**, com o objetivo de consolidar e aplicar os conhecimentos adquiridos durante o curso por meio de uma ferramenta de análise e validação de conjuntos de dados.