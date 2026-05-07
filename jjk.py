import ctypes
import os


winmm = ctypes.WinDLL('winmm')

def tocar(arquivo):
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), arquivo)
    winmm.mciSendStringW(f'open "{caminho}" type mpegvideo alias musica', None, 0, None)
    winmm.mciSendStringW('play musica', None, 0, None)

def parar():
    winmm.mciSendStringW('stop musica', None, 0, None)
    winmm.mciSendStringW('close musica', None, 0, None)

while True:
    print("\n" + "="*45)
    print("       ⚡  JUJUTSU KAISEN EDITS  ⚡")
    print("="*45)
    print("  [1] Ryomen Sukuna / Satoru Gojo")
    print("  [2] Kinji Hakari")
    print("  [3] Yuji Itadori")
    print("  [4] Yuki Tsukumo")
    print("  [5] Naoya Zenin")
    print("  [6] Ryu Ishigori")
    print("  [7] Ryu Ishigori / Yuta Okkotsu")
    print("  [8] Ryu Ishigori / Yuta Okkotsu / Takako Uro")
    print("  [9] Parar música")
    print("  [0] Sair")
    print("="*45)

    escolha = input("\nEscolha um personagem: ").strip()

    if escolha == "0":
        parar()
        print("\nSaindo... ✌️")
        break
    elif escolha == "1":
        parar()
        tocar("gojo-sukuna_KnNmmfYR.mp3")
        print("▶️  Tocando: Ryomen Sukuna / Satoru Gojo")
    elif escolha == "2":
        parar()
        tocar("HAKARI.mp3")
        print("▶️  Tocando: Kinji Hakari")
    elif escolha == "3":
        parar()
        tocar("YUJI-ITADORI.mp3")
        print("▶️  Tocando: Yuji Itadori")
    elif escolha == "4":
        parar()
        tocar("YukiTsukumo.mp3")
        print("▶️  Tocando: Yuki Tsukumo")
    elif escolha == "5":
        parar()
        tocar("Naoya-Zenin.mp3")
        print("▶️  Tocando: Naoya Zenin")
    elif escolha == "6":
        parar()
        tocar("RYU-JANE-JULIET-ISHIGORI.mp3")
        print("▶️  Tocando: Ryu Ishigori")
    elif escolha == "7":
        parar()
        tocar("Yuta-vs-Ryu-.mp3")
        print("▶️  Tocando: Ryu Ishigori / Yuta Okkotsu")
    elif escolha == "8":
        parar()
        tocar("yuta-vs-ryu-vs-uro-triple-domain-clash.mp3")
        print("▶️  Tocando: Ryu Ishigori / Yuta Okkotsu / Takako Uro")
    elif escolha == "9":
        parar()
        print("⏹️  Música parada.")
    else:
        print("⚠️  Opção inválida!")