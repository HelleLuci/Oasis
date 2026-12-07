import random

# ==========================================
# 🌿 RECURSOS BOTÂNICOS
# ==========================================
class Fruto:
    def __init__(self, nome: str, cor: str, nutricao: float, tamanho_semente: float = 1.0):
        if not nome or not nome.strip():
            raise ValueError("O fruto precisa ter um nome válido.")
        if nutricao <= 0:
            raise ValueError("O valor nutricional do fruto deve ser positivo.")
        if tamanho_semente <= 0:
            raise ValueError("O tamanho da semente deve ser maior que zero.")

        self.nome = nome.strip()
        self.cor = cor.strip()
        self.nutricao = nutricao
        self.tamanho_semente = tamanho_semente


# ==========================================
# 🧬 CLASSE BASE: CRIATURA (POO & SEGURANÇA)
# ==========================================
class Criatura:
    def __init__(self, nome_individual: str, especie: str, energia_inicial: float):
        if not nome_individual or not nome_individual.strip():
            raise ValueError("Toda criatura precisa de um nome individual.")
        if energia_inicial <= 0:
            raise ValueError("A energia inicial deve ser maior que zero.")

        self.nome = nome_individual.strip()
        self.especie = especie.strip()
        self._energia = float(energia_inicial)
        self.vivo = True

    @property
    def energia(self) -> float:
        return self._energia

    @energia.setter
    def energia(self, valor: float):
        if valor <= 0:
            self._energia = 0.0
            if self.vivo:
                self.vivo = False
                print(f"🥀 O ciclo de {self.nome} ({self.especie}) chegou ao fim na mata.")
        else:
            self._energia = round(valor, 2)

    def gastar_energia(self, custo: float):
        if self.vivo:
            self.energia -= custo


# ==========================================
# 🦅 RAMO DAS AVES
# ==========================================
class Ave(Criatura):
    def __init__(self, nome_individual: str, especie: str, tamanho_bico: float, energia_inicial: float = 50.0):
        super().__init__(nome_individual, especie, energia_inicial)
        if tamanho_bico <= 0:
            raise ValueError("O tamanho do bico deve ser positivo.")
        self.bico = tamanho_bico

    def respirar(self):
        if self.vivo:
            print(f"🍃 O {self.especie} '{self.nome}' está respirando o ar puro pós-chuva.")
            self.gastar_energia(2.0)

    def alimentar(self, fruto: Fruto) -> bool:
        if not self.vivo:
            return False

        # RN02: Compatibilidade morfológica (bico vs. semente)
        if self.bico < fruto.tamanho_semente:
            print(f"⚠️ {self.nome} tentou comer {fruto.nome}, mas a semente ({fruto.tamanho_semente}cm) é grande demais para seu bico ({self.bico}cm).")
            return False

        self.energia += fruto.nutricao
        print(f"🍉 {self.nome} se alimentou de {fruto.nome}. Energia atual: {self.energia}")
        return True


class Tucano(Ave):
    def __init__(self, nome_individual: str):
        super().__init__(nome_individual, especie="Tucano-çu", tamanho_bico=4.5)

    def alimentar(self, fruto: Fruto) -> bool:
        if not self.vivo:
            return False

        if fruto.nome == "Palmeira-Juçara" and self.bico >= fruto.tamanho_semente:
            self.energia += (fruto.nutricao * 1.5)
            print(f"🦜 LENDÁRIO! O Tucano {self.nome} engoliu o coquinho de {fruto.nome} inteiro! Energia bônus: {self.energia}")
            return True

        return super().alimentar(fruto)


class Sanhaco(Ave):
    def __init__(self, nome_individual: str):
        super().__init__(nome_individual, especie="Sanhaço-cinzento", tamanho_bico=1.2)

    def cantar(self):
        if self.vivo:
            print(f"🎶 O Sanhaço {self.nome} soltou um canto agudo nas palmeiras.")
            self.gastar_energia(1.5)


# ==========================================
# 🐆 RAMO DOS MAMÍFEROS
# ==========================================
class Mamifero(Criatura):
    def __init__(self, nome_individual: str, especie: str, velocidade: float, energia_inicial: float = 60.0):
        super().__init__(nome_individual, especie, energia_inicial)
        if velocidade <= 0:
            raise ValueError("A velocidade deve ser maior que zero.")
        self.velocidade = velocidade

    def circular_no_territorio(self):
        if self.vivo:
            print(f"🐾 O {self.especie} {self.nome} está patrulhando as margens do córrego.")
            self.gastar_energia(4.0)


class PorcoDoMato(Mamifero):
    def __init__(self, nome_individual: str):
        super().__init__(nome_individual, especie="Porco-do-mato", velocidade=35.0)
        self.tamanho_bando = random.randint(3, 10)

    def fucar_solo(self):
        if self.vivo:
            print(f"🐗 {self.nome} e seu bando de {self.tamanho_bando} porcos estão fuçando as raízes.")
            self.gastar_energia(3.0)


class OncaParda(Mamifero):
    def __init__(self, nome_individual: str):
        super().__init__(nome_individual, especie="Onça-parda", velocidade=60.0)
        self.cacadas_com_sucesso = 0

    def predar(self, presa: PorcoDoMato) -> bool:
        if not self.vivo or not presa.vivo:
            return False

        print(f"\n⚡ ALERTA DE PREDAÇÃO: A Onça {self.nome} avistou o {presa.especie} {presa.nome}!")

        fator_fuga = presa.velocidade + random.randint(0, 30)
        fator_ataque = self.velocidade + random.randint(0, 20)

        if fator_ataque > fator_fuga:
            presa.energia = 0  # Aciona automaticamente a mudança de estado para vivo = False
            self.energia += 40
            self.cacadas_com_sucesso += 1
            print(f"💥 SURREAL! A Onça {self.nome} foi mais rápida ({fator_ataque} vs {fator_fuga}) e abateu {presa.nome}!")
            return True
        else:
            self.gastar_energia(15.0)
            print(f"💨 FUGIU! {presa.nome} usou o bando como distração e escapou! ({fator_fuga} vs {fator_ataque})")
            return False
