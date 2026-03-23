import json
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer


# CONFIGURAÇÕES


MODEL_PATH = r"C:\Users\Instrutor\Desktop\codigo\vosk-model-small-pt-0.3"
SAMPLE_RATE = 16000

# Frase considerada correta
FRASE_CORRETA = [
    "você ganhou um coração",
    "voce ganhou um coracao"
]

# Comando para encerrar
FRASE_ENCERRAR = "Encerrar"


# FILA DE ÁUDIO


q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))


# INÍCIO


print("Iniciando sistema de reconhecimento de voz...") \

model = Model(MODEL_PATH)

# Reconhecimento restrito apenas às frases principais
recognizer = KaldiRecognizer(
    model,
    SAMPLE_RATE,
    '["você ganhou um coração", "Encerrar"]'
)

print("Sistema pronto.")
print('Diga: "Você ganhou um coração"')
print('Ou diga: "Encerrar" para sair.\n')


# ÁUDIO


with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback):

    while True:
        data = q.get()

        if recognizer.AcceptWaveform(data):
            resultado = json.loads(recognizer.Result())
            texto = resultado.get("text", "").strip().lower()

            if not texto:
                continue

            print("Reconhecido:", texto)

            # Encerrar sistema
            if texto == FRASE_ENCERRAR:
                print("Encerrando sistema.")
                break

            # Frase correta
            elif texto in FRASE_CORRETA:
                print("Frase correta detectada.")
                print("Ativando coração.\n")

            # Qualquer outra coisa é incorreta
            else:
                print("Frase incorreta.\n")

print("Sistema finalizado.")