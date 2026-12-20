# Testes de Segurança e Análise de Riscos

Este documento define orientações para realizar análises de segurança de maneira estruturada, defensiva e padronizada.

Seu objetivo é orientar o agente na identificação de vulnerabilidades, avaliação de riscos, recomendação de correções e validação dos resultados.

## Testes de Segurança

Testes de segurança são procedimentos utilizados para identificar falhas em aplicações, sistemas e infraestruturas.

Devem ser realizados somente em ambientes próprios ou com autorização explícita.

Tipos de testes:

- Análise estática de código (SAST);
- Análise de dependências;
- Revisão de configurações;
- Análise de autenticação e autorização;
- Verificação de exposição de serviços;
- Testes de segurança em aplicações web;
- Validação de correções.
- Avaliação de Riscos

Toda vulnerabilidade identificada deve ser avaliada considerando dois fatores principais.

## Impacto

Representa as consequências que a exploração de uma vulnerabilidade pode causar.

Classificações:

- Baixo: consequências limitadas;
- Médio: comprometimento parcial de informações ou funcionalidades;
- Alto: comprometimento significativo de dados ou sistemas;
- Crítico: comprometimento grave de ativos essenciais.

## Probabilidade

Representa a possibilidade de exploração da vulnerabilidade nas condições observadas.

Classificações:

- Baixa: exige condições específicas ou apresenta obstáculos relevantes;
- Média: pode ocorrer em determinadas condições;
- Alta: apresenta condições favoráveis para exploração.

A severidade deve considerar conjuntamente o impacto e a probabilidade.

A classificação deve ser acompanhada de uma justificativa baseada nas evidências disponíveis.

## Registro de Vulnerabilidades

Cada vulnerabilidade deve possuir um registro individual.

Informações necessárias:

- Identificador;
- Nome da vulnerabilidade;
- Ativo afetado;
- Descrição;
- Evidências;
- Impacto;
- Probabilidade;
- Severidade;
- Classificação CWE ou CVE, quando aplicável;
- Recomendação de correção;
- Resultado da validação.

Não atribuir identificadores CVE ou CWE sem fundamento.

## Validação de Correções

Após aplicar uma correção, realizar uma nova avaliação para verificar sua eficácia.

Status possíveis:

- Pendente: correção ainda não realizada;
- Corrigida: testes confirmam que a falha foi eliminada;
- Mitigada: o risco foi reduzido, mas a falha permanece;
- Não validada: não existem evidências suficientes para confirmar o resultado.

## Boas Práticas de Testes

- Confirmar autorização antes de qualquer teste;
- Definir o escopo da avaliação;
- Priorizar procedimentos não destrutivos;
- Registrar evidências;
- Evitar conclusões sem comprovação;
- Priorizar vulnerabilidades de maior severidade;
- Recomendar correções proporcionais ao risco;
- Repetir os testes após as correções;
- Documentar os resultados.
- Padronização dos Relatórios

Todas as análises devem seguir a mesma estrutura:

- Resumo;
- Vulnerabilidade identificada;
- Evidências;
- Impacto;
- Probabilidade;
- Severidade;
- Investigação;
- Correção recomendada;
- Validação;
- Aprendizado.

Essa padronização permite comparar diferentes avaliações, acompanhar melhorias e priorizar ações de segurança.