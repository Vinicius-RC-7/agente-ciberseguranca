DIO Agent — Aprimoramento em Security Testing

Projeto de especialização do DIO Agent em Segurança da Informação, desenvolvido como parte do desafio da DIO.

O objetivo é transformar o agente em um mentor de cibersegurança capaz de orientar estudantes na realização de testes de segurança, identificação de vulnerabilidades, avaliação de riscos e validação de correções.

A especialização utiliza arquivos Markdown para ensinar ao agente novos conhecimentos, comportamentos e processos, sem necessidade de treinamento de modelos.

Objetivo da Especialização

Desenvolver uma habilidade de testes de segurança que permita ao DIO Agent:

orientar análises de segurança em ambientes próprios ou autorizados;
identificar possíveis vulnerabilidades em aplicações e infraestruturas;
avaliar impacto, probabilidade e severidade;
apresentar recomendações de correção;
validar melhorias aplicadas;
produzir relatórios padronizados para comparação entre diferentes cenários.

A proposta é ensinar o estudante a pensar como um profissional de segurança, compreendendo não apenas as falhas, mas também seus riscos e formas de prevenção.

Por que esses dois tópicos foram escolhidos?

1. Skill de Testes de Segurança (security-testing)

Foi escolhida para ensinar o agente a conduzir avaliações de segurança de forma estruturada, investigando vulnerabilidades, respeitando o escopo autorizado e orientando a validação das correções, sendo útil para o estudante.

2. Padronização da Análise de Riscos

Foi escolhida para garantir que todas as vulnerabilidades sejam avaliadas pelos mesmos critérios: impacto, probabilidade e severidade. Isso permite comparar diferentes cenários, justificar os riscos encontrados e priorizar as correções.

Objetivo das melhorias

As duas propostas se complementam para transformar o DIO Agent em um mentor de cibersegurança que não apenas identifica possíveis falhas, mas também ensina como investigá-las, avaliar seus riscos e corrigi-las.

Arquivos Criados e Modificados
1. Skill de Testes de Segurança

Criada uma nova skill especializada em testes de segurança em skills/security-testing/SKILL.md e um README.md que a explica para pessoas.

Ela define um processo para:

Entender o cenário.
Confirmar autorização e definir o escopo.
Identificar possíveis vulnerabilidades.
Avaliar os riscos.
Investigar problemas.
Recomendar correções.
Validar os resultados.

A skill também estabelece regras para análises defensivas, utilização de ambientes autorizados e apresentação de evidências.

Apresenta o objetivo e o fluxo de funcionamento da especialização.

2. Base de Conhecimento

Novo arquivo de conhecimento dedicado à metodologia de testes de segurança em agent/knowledge/security-testing.md.

Contém:

tipos de testes de segurança;
critérios de avaliação de impacto;
critérios de avaliação de probabilidade;
matriz de severidade;
registro de vulnerabilidades;
validação de correções;
padronização dos relatórios.

3. Personalidade do Agente

Foi acrescentado um complemento à seção de especialização em segurança em agent/persona.md.

A adição orienta o agente a atuar também como mentor em testes de segurança, priorizando investigação, avaliação de riscos, evidências e validação de correções.

O conteúdo original da persona foi preservado.

4. Instruções do Agente

Foi acrescentada uma seção chamada Security Testing, integrando a nova especialização às instruções gerais do agente AGENTS.md.

Essa seção direciona o agente para a skill e sua base de conhecimento, além de orientar a organização dos resultados.

O conteúdo original do arquivo foi preservado.

Padronização da Análise de Riscos

Uma das principais melhorias implementadas é a utilização de um formato único para avaliar vulnerabilidades.

Cada análise considera três critérios:

Impacto:	Consequências que a vulnerabilidade pode causar
Probabilidade:	Possibilidade de exploração nas condições identificadas
Severidade:	Classificação consolidada do risco

As classificações são acompanhadas de justificativas baseadas nas evidências disponíveis.

Formato dos Relatórios

As análises seguem uma estrutura consistente:

Resumo;
Vulnerabilidade identificada;
Evidências;
Impacto;
Probabilidade;
Severidade;
Investigação;
Correção recomendada;
Validação;
Aprendizado.

Essa padronização facilita a comparação entre diferentes avaliações e ajuda a priorizar as correções.

Como Executar

1. Preparar o ambiente

Clone o repositório

Entre na pasta do projeto

2. Instalar o Hermes

Consulte a documentação oficial do Hermes para instalar e configurar o ambiente:

https://hermesagent.nousresearch.com/

3. Executar o agente

Abra o terminal do VS Code diretamente na raiz do projeto.

Execute:

hermes

O agente deverá carregar as instruções disponíveis no projeto, conforme a integração do harness com o padrão AGENTS.md.

4. Testar a especialização

Experimente solicitar:

Quero realizar testes de segurança em uma aplicação
web desenvolvida em Python.

Antes de sugerir qualquer procedimento, entenda
meu ambiente e pergunte sobre autorização e escopo.

Depois, oriente uma avaliação defensiva e apresente
os resultados com impacto, probabilidade e severidade.

Testes e Validação

A especialização pode ser avaliada em diferentes cenários de laboratório:

SQL Injection em uma aplicação de login;
configurações inseguras;
problemas de autenticação;
permissões inadequadas;
exposição desnecessária de serviços;
validação de correções em aplicações.

Os testes devem utilizar exclusivamente ambientes próprios ou autorizados.

Evidências dos Testes Práticos

Para verificar o funcionamento da especialização, foi realizado um teste prático por meio de uma conversa com o DIO Agent, utilizando um código de aplicação com uma vulnerabilidade.

Durante a avaliação, o agente foi solicitado a:

analisar o código e identificar a vulnerabilidade;
explicar como a falha ocorre e quais riscos representa;
avaliar impacto, probabilidade e severidade;
recomendar uma correção utilizando consultas parametrizadas;
analisar novamente o código após a correção, verificando se a vulnerabilidade foi mitigada.

Conclusão dos Testes
Foram realizados três testes práticos com o DIO Agent, utilizando diferentes códigos Python com problemas de segurança intencionais.

No primeiro teste, o agente identificou o armazenamento de senhas em texto puro, destacando os riscos de exposição de credenciais e recomendando o uso de algoritmos apropriados para armazenamento seguro de senhas.

No segundo teste, identificou uma possível vulnerabilidade de Path Traversal, explicando como a ausência de validação dos caminhos poderia permitir o acesso a arquivos fora do diretório pretendido.

No terceiro teste, identificou uma falha de execução de comandos do sistema operacional, causada pelo uso de subprocess.run() com shell=True e entrada controlada pelo usuário.

Os três resultados demonstraram que o agente consegue analisar diferentes categorias de vulnerabilidades, apresentar evidências no código, avaliar impactos e probabilidades, recomendar medidas corretivas e explicar os conceitos envolvidos.

Também foi possível observar que o agente diferencia vulnerabilidades confirmadas de hipóteses e considera o contexto antes de determinar os riscos.

Dessa forma, os testes demonstram a aplicação prática da especialização desenvolvida, aproximando o DIO Agent da atuação de um mentor de cibersegurança que ensina o estudante a investigar problemas, compreender riscos e pensar em soluções defensivas.

Melhorias Implementadas

A principal melhoria escolhida foi combinar uma skill de testes de segurança com um modelo padronizado de avaliação de riscos.

Com isso, o DIO Agent passa a ter uma orientação mais estruturada para:

conduzir análises antes de recomendar ações;
considerar o contexto e a autorização;
justificar a severidade das vulnerabilidades;
documentar evidências;
recomendar correções;
acompanhar a validação dos resultados.

Aprendizados

Durante o desenvolvimento, foi possível compreender como especializar um agente de IA utilizando arquivos Markdown, sem realizar treinamento de modelos.

Também foi possível explorar a importância de separar personalidade, instruções, conhecimentos e skills, tornando o agente mais organizado e especializado.

O projeto demonstra como instruções bem estruturadas podem transformar um agente genérico em um mentor direcionado a uma área específica da tecnologia.

Projeto desenvolvido como parte do desafio prático de especialização do DIO Agent em Segurança da Informação.

Foram utilizados os arquivos base fornecidos e os referentes à aula para a continuacao do projeto.