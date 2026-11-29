import random

#daftar state yang bisa dilakuin NPC
daftar_state = ["EXPLORATION", "ATTACK", "RETREAT"]

# matriks transisi dengan jumlah peluang perbaris = 1.0
transisi = {
    "EXPLORATION": [0.60, 0.35, 0.05],
    "ATTACK": [0.20, 0.70, 0.10],
    "RETREAT": [0.50, 0.10, 0.40]
}

# function buat pilih state selanjutnya sesuai bobot peluang
def state_selanjutnya(state_sekarang):
    peluang = transisi[state_sekarang]
    hasil = random.choices(daftar_state, weights=peluang, k=1)
    return hasil[0]

# state awal NPC
state = "EXPLORATION"

#simulasi 
for i in range(10):
    state = state_selanjutnya(state)
    print(f"Step {i + 1}: {state}")