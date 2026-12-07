# Arquitetura e Segurança

1. Regras de Negócio do Ecossistema (RN)

• RN01 – Metabolismo e Sobrevivência: Todo ser vivo inicia com energia definida pela espécie e perde energia a cada ciclo (simular_ciclo). Se energia <= 0, o estado muda para vivo = False e a criatura não pode mais executar ações.

• RN02 – Compatibilidade Morfológica (Bico vs. Semente): Uma Ave só consegue consumir um Fruto se o tamanho do seu bico (bico) for maior ou igual ao diâmetro da semente (tamanho_semente).

• RN03 – Finitude de Recursos: Ao ser consumido por uma ave, o Fruto é removido da lista frutos_disponiveis do Ecossistema (impedindo duplicação infinita de alimento).

• RN04 – Dinâmica de Predação: Apenas predadores vivos podem caçar presas vivas. O sucesso depende do cálculo probabilístico entre velocidade de ataque e fator de fuga.

1. Matriz de Riscos e Mitigação (Security by Design)

| Risco Identificado | Impacto no Sistema | Estratégia de Mitigação / Correção |
| :--- | :--- | :--- |
| **Injeção de Dados Inválidos** (ex.: energia negativa, bico zero ou nome vazio) | Quebra a lógica biológica e gera estados inconsistentes na memória. | Aplicar **Programação Defensiva** usando `@property` e *setters* que lançam `ValueError` para valores fora do padrão. |
| **Execução de Ações por Entidades Mortas** ("Zumbis" no ecossistema) | Uma onça abatida continua caçando ou consumindo recursos do ambiente. | Validar `if not self.vivo:` no início de todos os métodos de ação e filtrar criaturas mortas no ciclo. |
| **Loop Infinito / Exaustão de Memória** (crescimento descontrolado de frutos/ciclos) | Travamento da aplicação ou consumo excessivo de RAM ao rodar simulações longas. | Definir uma capacidade máxima de carga (*carrying capacity*) no `Ecossistema` e limitar ciclos por execução. |
| **Vulnerabilidades em Bibliotecas Externas** (`matplotlib`, `streamlit`) | Risco de falhas de segurança conhecidas em dependências desatualizadas. | Fixar versões seguras no arquivo `requirements.txt` e auditar regularmente com `pip-audit`. |

1. Plano de Testes Previstos (pytest)

• CT01 (Teste de Limite Biológico): Tentar alimentar um Sanhaco (bico 1.2) com um fruto grande (semente 3.0) → Resultado esperado: Alimentação negada e energia inalterada.

• CT02 (Teste de Integridade de Estado): Reduzir a energia de um PorcoDoMato a zero e tentar executar fucar_solo() → Resultado esperado: Ação bloqueada.

• CT03 (Teste de Segurança / Input Malicioso): Instanciar Fruto("Juçara", "Roxo", -50) → Resultado esperado: Sistema bloqueia a criação e dispara ValueError.
