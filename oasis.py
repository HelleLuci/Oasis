# Juntamos as duas engrenagens do nosso ecossistema
from src.ambiente import Ecossistema
from src.criaturas import Tucano, Sanhaco, PorcoDoMato, OncaParda, Fruto

# 1. Criando o Oásis
meu_oasis = Ecossistema("Córrego da Mata Ciliar de Jaú")

# 2. Dando vida aos indivíduos únicos na memória
morador_ilustre = Tucano("Lendário 5-0")
azulzinho = Sanhaco("Garrincha")
chico_porco = PorcoDoMato("Chico")
visitante_felina = OncaParda("Sussuarana")

# Palmeira-Juçara com semente de 2.5cm (o Tucano engole inteiro; o Sanhaço não!)
jucara = Fruto("Palmeira-Juçara", "Roxo-Escuro", 30, tamanho_semente=2.5)
pitanga = Fruto("Pitanga-do-Cerrado", "Vermelho", 15, tamanho_semente=0.8)

# 3. Todos habitam o mesmo território
meu_oasis.registrar_ave(morador_ilustre)
meu_oasis.registrar_ave(azulzinho)
meu_oasis.registrar_mamifero(chico_porco)
meu_oasis.registrar_mamifero(visitante_felina)
meu_oasis.brotar_fruto(jucara)
meu_oasis.brotar_fruto(pitanga)

# 4. Executamos dois dias autônomos na mata
meu_oasis.simular_ciclo()
meu_oasis.simular_ciclo()