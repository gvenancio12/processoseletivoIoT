### 👤 Identificação do Candidato

- **Nome completo:** Guilherme Venâncio
- **GitHub:** gvenancio12

---

## 1️⃣ Visão Geral da Solução

O projeto consiste em um sistema de detecção de vazamentos em telhados utilizando sensores de umidade. 
- **Objetivo:** Notificar o usuário imediatamente sobre infiltrações para evitar danos estruturais.
- **Funcionamento:** O sistema monitora o sensor e sinaliza via LEDs e Alarme Sonoro. O sistema possui uma função de "reconhecimento" para silenciar o alarme sonoro sem desligar o alerta visual.
- **Interação:** O usuário pode visualizar o status (LED Verde/Vermelho) e interagir através de um botão de silenciamento.

---

## 2️⃣ Arquitetura do Sistema Embarcado

O firmware foi estruturado em uma **Máquina de Estados Lógica**, permitindo um fluxo claro de controle:
1. **NORMAL:** Sensor seco, apenas LED Verde ativo.
2. **ALERTA:** Vazamento detectado, LED Vermelho e Alarme Sonoro oscilando.
3. **MUTADO:** Alarme sonoro desativado pelo usuário, mas LED Vermelho permanece aceso enquanto houver vazamento.

A temporização do alerta visual/sonoro utiliza **ticks de sistema**, garantindo que o processador continue lendo os botões e sensores sem interrupções.

---

## 3️⃣ Componentes Utilizados na Simulação

- **Microcontrolador:** ESP32 DevKit v4.
- **Sensor de Vazamento:** Slide Switch (conectado ao pino 15 com Pull-Down).
- **Botão de Mute:** Pushbutton (conectado ao pino 16 com Pull-Up interno).
- **Indicadores Visuais:** LEDs Verde (pino 13) e Vermelho (pino 14).
- **Indicador Sonoro:** Buzzer piezoelétrico (pino 12).
- **Resistores:** 220Ω para proteção dos LEDs.

---

## 4️⃣ Decisões Técnicas Relevantes

- **Programação em MicroPython:** Escolhida pela agilidade no desenvolvimento e legibilidade do código.
- **Lógica Não-Bloqueante:** O uso de `time.ticks_ms()` permite que o sistema responda instantaneamente ao botão de mute, mesmo durante o ciclo de alerta.
- **Estado de Retenção:** O estado `MUTADO` garante que o alarme sonoro não volte a tocar sozinho enquanto o sensor ainda detectar água, respeitando a ação do usuário.

---

## 5️⃣ Resultados Obtidos

- O sistema opera conforme o esperado no simulador Wokwi.
- A transição entre os estados é fluida e o consumo de CPU é otimizado pelo pequeno atraso de 10ms no loop principal.
- O projeto cumpre os requisitos de organização e funcionalidade para um sistema de monitoramento IoT básico.

---