# 🎮 Aventura Plataforma

Um jogo de plataforma 2D desenvolvido em Python usando Pygame Zero. Colete moedas, evite inimigos e complete o desafio!

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Pygame Zero](https://img.shields.io/badge/Pygame%20Zero-1.2+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📋 Sobre o Projeto

Aventura Plataforma é um jogo educativo desenvolvido em Python que implementa mecânicas clássicas de jogos de plataforma, incluindo:

- Sistema de física com gravidade e pulo
- Detecção de colisão precisa
- Inimigos com inteligência artificial básica (patrulha)
- Sistema de pontuação e vidas
- Animação de sprites
- Efeitos sonoros sintetizados
- Menu interativo completo

## 🎯 Objetivo do Jogo

- 🪙 **Coletar todas as 5 moedas douradas**
- ❤️ **Evitar os inimigos vermelhos** (eles tiram vida!)
- 🏆 **Sobreviver com suas 3 vidas**
- ⭐ **Ganhar o jogo coletando todas as moedas**

## 🕹️ Controles

| Tecla | Ação |
|-------|------|
| `←` `→` | Mover esquerda/direita |
| `ESPAÇO` | Pular |
| `MOUSE` | Interagir com menu |
| `ESC` | Voltar ao menu (em telas de fim de jogo) |

## 🚀 Como Executar

### Pré-requisitos

- Python 3.12 ou superior
- Pygame Zero 1.2 ou superior

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/aglayrton/kodland-python.git
cd kodland-python/platformer_game
```

2. Instale as dependências:
```bash
# Ubuntu/Debian
sudo apt-get install python3-pgzero

# Ou via pip
pip install pgzero
```

### Executar o jogo

```bash
pgzrun platformer_game.py
```

Ou execute diretamente com Python:
```bash
python3 platformer_game.py
```

## 🎨 Características

### Menu Principal
- **Iniciar Jogo** - Começa uma nova partida
- **Instruções** - Exibe os controles e objetivos
- **Som** - Liga/Desliga efeitos sonoros
- **Sair** - Fecha o jogo

### Mecânicas de Jogo
- **Física Realista**: Sistema de gravidade e pulo com física precisa
- **Colisão**: Detecção de colisão entre jogador, inimigos, moedas e plataformas
- **Inimigos Inteligentes**: Patrulham áreas específicas automaticamente
- **Sistema de Vidas**: 3 vidas, perde ao cair ou encostar em inimigos
- **Pontuação**: Ganhe 10 pontos por cada moeda coletada

### Efeitos Visuais
- Animação de sprites para personagens
- Animação de flutuação para moedas
- Feedback visual ao coletar moedas
- Tela de vitória animada

### Efeitos Sonoros
- Som de pulo
- Som ao coletar moedas
- Som ao levar dano
- Sons de interface (botões)
- Som especial de vitória

## 🏗️ Estrutura do Código

O projeto utiliza programação orientada a objetos com as seguintes classes:

- `SpriteAnimado`: Classe base para sprites com animação
- `Jogador`: Controla o personagem jogável
- `Inimigo`: Gerencia inimigos com patrulha automática
- `Moeda`: Itens colecionáveis
- `Botao`: Botões interativos do menu

## 🛠️ Tecnologias Utilizadas

- **Python 3.12**: Linguagem de programação principal
- **Pygame Zero**: Framework para desenvolvimento de jogos 2D
- **NumPy**: Geração de efeitos sonoros sintetizados
- **Math & Random**: Cálculos matemáticos e aleatoriedade

## 📦 Estrutura de Arquivos

```
platformer_game/
├── platformer_game.py    # Código principal do jogo
├── README.md             # Este arquivo
├── images/               # Pasta para sprites (opcional)
└── sounds/               # Pasta para arquivos de som (opcional)
```

## 🎓 Conceitos Implementados

Este projeto demonstra diversos conceitos de programação:

- **POO**: Classes, herança, encapsulamento
- **Física de Jogos**: Gravidade, velocidade, aceleração
- **Detecção de Colisão**: AABB (Axis-Aligned Bounding Box)
- **Máquina de Estados**: Gerenciamento de telas do jogo
- **Game Loop**: Ciclo de atualização e renderização
- **Event Handling**: Captura de eventos de teclado e mouse

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'pgzero'"
```bash
pip install pgzero
```

### Erro: "No module named 'numpy'"
```bash
pip install numpy
```

### O jogo não abre/trava
- Verifique se tem ambiente gráfico (X11/Wayland)
- Tente executar com `pgzrun` ao invés de `python`

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 👨‍💻 Autor

Desenvolvido por Aglayrton Juliao

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abrir um Pull Request

## 📞 Suporte

Se encontrar problemas ou tiver sugestões, por favor abra uma issue no GitHub.

## 🎮 Screenshots

_Em breve: Adicione aqui screenshots do seu jogo!_

## ⭐ Mostre seu apoio

Se você gostou deste projeto, considere dar uma ⭐️!

---

**Divirta-se jogando! 🎉**
