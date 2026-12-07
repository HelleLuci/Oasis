import random
from criaturas import Ave, Mamifero, Fruto, OncaParda, PorcoDoMato

class Ecossistema:
    CAPACIDADE_MAXIMA_FRUTOS = 20

    def __init__(self, nome_lugar: str):
        if not nome_lugar or not nome_lugar.strip():
            raise ValueError("O ecossistema precisa de um nome válido.")
        self.lugar = nome_lugar.strip()
        self.aves_no_local: list[Ave] = []
        self.mamiferos_no_local: list[Mamifero] = []
        self.frutos_disponiveis: list[Fruto] = []
        self.dia_atual = 0

    def registrar_ave(self, ave: Ave):
        self.aves_no_local.append(ave)

    def registrar_mamifero(self, mamifero: Mamifero):
        self.mamiferos_no_local.append(mamifero)

    def brotar_fruto(self, fruto: Fruto):
        if len(self.frutos_disponiveis) < self.CAPACIDADE_MAXIMA_FRUTOS:
            self.frutos_disponiveis.append(fruto)
        else:
            print(f"🌱 O solo de {self.lugar} atingiu sua capacidade máxima de frutos.")

    def simular_ciclo(self):
        self.dia_atual += 1
        print(f"\n==========================================")
        print(f"🌅 DIA {self.dia_atual} NO {self.lugar.upper()}")
        print(f"==========================================")

        # 1. Movimento e metabolismo das aves vivas
        for ave in [a for a in self.aves_no_local if a.vivo]:
            ave.respirar()
            if self.frutos_disponiveis and ave.energia < 60:
                fruto_escolhido = random.choice(self.frutos_disponiveis)
                if ave.alimentar(fruto_escolhido):
                    self.frutos_disponiveis.remove(fruto_escolhido)

        # 2. Movimento e interações dos mamíferos vivos
        for mamifero in [m for m in self.mamiferos_no_local if m.vivo]:
            mamifero.circular_no_territorio()
            if isinstance(mamifero, PorcoDoMato):
                mamifero.fucar_solo()
            elif isinstance(mamifero, OncaParda) and mamifero.energia < 55:
                presas_vivas = [m for m in self.mamiferos_no_local if isinstance(m, PorcoDoMato) and m.vivo]
                if presas_vivas:
                    mamifero.predar(random.choice(presas_vivas))