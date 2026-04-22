# Monitoramento de Infiltração em Telhados (IoT)

### Identificação
* **Nome:** Guilherme Venâncio
* **GitHub:** [gvenancio12](https://github.com/gvenancio12)

---

## Visão Geral
Este projeto foi desenvolvido como uma solução prática para identificar vazamentos em telhados de forma imediata, utilizando sensores de umidade para prevenir danos estruturais. O sistema monitora o ambiente e utiliza alertas visuais (LEDs) e sonoros (Buzzer), contando com uma função de "reconhecimento" que permite ao usuário silenciar o alarme sem interromper o aviso visual enquanto o problema persistir.

## Arquitetura e Lógica de Controle
O firmware foi estruturado em torno de uma **Máquina de Estados**, o que permite um gerenciamento claro do comportamento do sistema em diferentes cenários:

1.  **NORMAL:** Condição de sensor seco. Apenas o LED verde permanece ativo.
2.  **ALERTA:** Infiltração detectada. O LED vermelho e o alarme sonoro operam de forma intermitente.
3.  **MUTADO:** Estado ativado pelo usuário através de um botão. O buzzer é silenciado, mas o LED vermelho mantém-se aceso de forma fixa para indicar que o vazamento ainda não foi resolvido.

Toda a temporização dos alertas foi implementada utilizando **ticks de sistema** (`time.ticks_ms()`). Esta abordagem não-bloqueante é fundamental para garantir que o processador continue lendo as entradas dos sensores e botões instantaneamente, sem as pausas típicas de funções como o `delay()`.

## Hardware e Componentes (Simulação)
A simulação foi montada no Wokwi utilizando os seguintes componentes:
* **Microcontrolador:** ESP32 DevKit v4.
* **Sensores e Inputs:** Slide Switch (simulando o sensor de vazamento no pino 15) e um Pushbutton para o mute (pino 16 com Pull-Up interno).
* **Atuadores:** LEDs Verde (pino 13) e Vermelho (pino 14), além de um Buzzer piezoelétrico (pino 12).
* **Proteção:** Resistores de 220Ω para os LEDs.

## Notas de Implementação
* **Escolha do MicroPython:** Optei pelo MicroPython pela rapidez na prototipagem e pela facilidade de leitura do código, o que ajuda na manutenção futura do projeto.
* **Eficiência:** O loop principal inclui um pequeno atraso de 10ms apenas para otimizar o consumo de CPU na simulação, mantendo a responsividade do sistema.
* **Estado de Retenção:** O estado `MUTADO` foi desenhado para garantir que o alarme sonoro não volte a tocar autonomamente enquanto o sensor ainda detectar água, respeitando a decisão de silenciamento do usuário.