# DIO Agent - Especialização em AppSec

## Sobre o projeto

Este projeto consiste na evolução do DIO Agent, um agente de IA desenvolvido para auxiliar estudantes no aprendizado de tecnologia.

Para esta especialização, escolhi implementar uma skill voltada para **AppSec (Application Security)**, com o objetivo de transformar o agente em um mentor de segurança de aplicações, capaz de analisar códigos, identificar vulnerabilidades, avaliar riscos e orientar correções.

## Arquivos criados e modificados

### Arquivos criados

-   `dio-agent-main/skills/appsec-analysis/SKILL.md`
-   `dio-agent-main/skills/appsec-analysis/README.md`
-   `dio-agent-main/agent/knowledge/security-basics.md`

### Arquivos modificados

-   `dio-agent-main/AGENTS.md`
-   `dio-agent-main/agent/persona.md`


## Como utilizar e testar

Para executar o projeto, é necessário ter o Hermes instalado e abrir o terminal do VS Code diretamente na pasta principal do DIO Agent.

Após iniciar o Hermes com o comando `hermes`, utilizei o seguinte prompt para carregar a nova skill:

text

```
Carregue a skill appsec-analysis e explique qual processo
você deve seguir para analisar a segurança de uma aplicação.

```

O agente conseguiu localizar a skill e explicou o processo de análise definido nas instruções do projeto.

Em seguida, ele perguntou se eu possuía uma aplicação ou trecho de código para analisar.

[!Resposta DIO Agent 1](./images/reposta-dio-agent-prompt-1-part-1.png)
[!Resposta DIO Agent 1](./images/reposta-dio-agent-prompt-1-part-2.png)

Respondi com:

text

```
sim tenho uma aplicação, ela se chama app.py, pode começar a analise dela.

```

O arquivo `app.py` utilizado nessa etapa é uma aplicação desenvolvida durante a própria aula deste projeto, com o objetivo de servir como exemplo prático para a análise de segurança.

Após receber a solicitação, o agente iniciou a análise da aplicação, seguindo as orientações estabelecidas nos arquivos do DIO Agent e o processo definido na skill de AppSec.

[!Resposta DIO Agent 2](./images/reposta-dio-agent-prompt-2.png)

## Resultado

O agente passou a atuar como um mentor de AppSec, conduzindo a análise de segurança de aplicações de maneira didática e estruturada.

Além de identificar possíveis vulnerabilidades, sua abordagem considera o contexto da aplicação, os riscos envolvidos, as possíveis correções e a validação das melhorias implementadas.

**Objetivo final:** incentivar o aprendizado de desenvolvimento seguro e ajudar estudantes a compreender como a segurança pode ser incorporada ao ciclo de desenvolvimento de software.
