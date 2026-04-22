import machine
import time

# Configuração de Pinos
SENSOR_PIN = 15  # Simulando o sensor de vazamento
LED_GREEN_PIN = 13  # LED Verde (Sem vazamento)
LED_RED_PIN = 14  # LED Vermelho (Vazamento detectado)
BUZZER_PIN = 12  # Alarme sonoro
BTN_MUTE_PIN = 16 # Botão de mute (reconhecimento)

sensor = machine.Pin(SENSOR_PIN, machine.Pin.IN, machine.Pin.PULL_DOWN)
btn_mute = machine.Pin(BTN_MUTE_PIN, machine.Pin.IN, machine.Pin.PULL_UP)
led_green = machine.Pin(LED_GREEN_PIN, machine.Pin.OUT)
led_red = machine.Pin(LED_RED_PIN, machine.Pin.OUT)
buzzer = machine.Pin(BUZZER_PIN, machine.Pin.OUT)

# Estados do sistema
ESTADO_NORMAL = 0
ESTADO_ALERTA = 1
ESTADO_MUTADO = 2

estado_atual = ESTADO_NORMAL

# Variáveis para a temporização não-bloqueante
ultimo_tempo_pisca = 0
intervalo_pisca = 300  # ms
estado_alerta_pino = 0

print("Teste")
print("Iniciando Verificador de Vazamento")

while True:
    estado_sensor = sensor.value()
    tempo_atual = time.ticks_ms()
    
    # Transições de Estado
    if estado_sensor == 0:
        if estado_atual != ESTADO_NORMAL:
            print("Status: Seco. Sem vazamentos.")
        estado_atual = ESTADO_NORMAL
    else:
        # Se tem vazamento e esta no normal, vai para alerta
        if estado_atual == ESTADO_NORMAL:
            print("ALERTA: Vazamento Detectado no Telhado!")
            estado_atual = ESTADO_ALERTA
            
        # Verifica se o botão de mute foi pressionado
        if estado_atual == ESTADO_ALERTA and btn_mute.value() == 0:
            print("Reconhecimento: Alarme silenciado.")
            estado_atual = ESTADO_MUTADO
            

    if estado_atual == ESTADO_NORMAL:
        led_green.value(1)
        led_red.value(0)
        buzzer.value(0)
        
    elif estado_atual == ESTADO_ALERTA:
        led_green.value(0)
        # Piscar LED e alarme sem travar o processador
        if time.ticks_diff(tempo_atual, ultimo_tempo_pisca) >= intervalo_pisca:
            estado_alerta_pino = not estado_alerta_pino
            led_red.value(estado_alerta_pino)
            buzzer.value(estado_alerta_pino)
            ultimo_tempo_pisca = tempo_atual
            
    elif estado_atual == ESTADO_MUTADO:
        led_green.value(0)
        buzzer.value(0) # Silenciado
        led_red.value(1) # Continua aceso fixo indicando que o vazamento ainda existe

    time.sleep(0.01) # Pequeno atraso apenas para não sobrecarregar o processador