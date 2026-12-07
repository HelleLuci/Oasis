# 🌿 Oásis: Simulador de Ecossistema e Vida Selvagem

> *"Plantar no estéril GitHub."*

O **Oásis** é um projeto de simulação biológica desenvolvido em Python que modela as interações, a cadeia alimentar e a dinâmica de sobrevivência de um ecossistema de mata ciliar inspirado no interior paulista.

Mais do que um exercício de código, este repositório é um manifesto artístico: a programação sendo utilizada como ferramenta para exercitar a consciência, observar padrões naturais e cultivar vida através da lógica pura.

![Onça-parda descansando na mata](assets/onca.gif)

---

## 🧬 Arquitetura do Universo (POO & Security by Design)

O sistema foi modelado aplicando **Programação Orientada a Objetos (POO)** e **Programação Defensiva**, garantindo que cada entidade gerencie seu próprio estado e interaja sob regras biológicas consistentes:

* `Criatura` *(Classe Base)*: Controla o ciclo de vida, metabolismo (`energia`), estado de sobrevivência (`vivo`) e validações de integridade.
* `Ave` (`Tucano`, `Sanhaço`): Modela a fauna alada, onde atributos morfológicos (como o tamanho do bico) determinam quais frutos podem ser consumidos.
* `Mamifero` (`OncaParda`, `PorcoDoMato`): Modela os mamíferos terrestres e a dinâmica probabilística de predação e fuga.
* `Fruto`: Representa os recursos botânicos finitos do território (como a Palmeira-Juçara), com atributos nutricionais e tamanho de semente.
* `Ecossistema`: Gerencia a passagem dos dias, a capacidade máxima do solo e as interações autônomas entre as espécies.

---

## 📚 Documentação Técnica & Segurança

Toda a engenharia de requisitos, regras de negócio, matriz de riscos e o plano de testes estão organizados na pasta `docs/`:

* [Regras de Negócio, Matriz de Riscos e Plano de Testes](docs/regras_e_riscos.md)

---

## 🚀 Como Executar

1. Clone este repositório e acesse a pasta do projeto:

```bash
git clone https://github.com/HelleLuci/Oasis.git
cd oasis
```

2. Execute a simulação principal:

```bash
python oasis.py
```

---

## 🛠️ Próximos Passos (Roadmap)

* [x] Refatoração da arquitetura POO com classe base `Criatura` e validações defensivas
* [x] Documentação de Regras de Negócio e Matriz de Riscos
* [ ] Implementação da suíte de testes automatizados (`pytest`)
* [ ] Criação de interface gráfica interativa com visualizações em paleta customizada

---

## 📸 Referências Pedagógicas e Inspirações

* **Didática Prática:** Estruturas de controle e semântica refinadas com o suporte pedagógico do professor Gustavo Guanabara (Curso em Vídeo).
* **Filosofia do Projeto:** *"Criar já basta. Criar é o único ímpeto verdadeiro da vida."*
