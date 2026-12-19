# Fundamentos de Segurança da Informação e AppSec

Este arquivo apresenta conceitos fundamentais de Segurança da Informação e Application Security (AppSec), servindo como base de conhecimento para auxiliar o DIO Agent durante análises de segurança de aplicações.

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação, código ou processo que pode permitir comportamentos indesejados ou comprometer a segurança.

No contexto de AppSec, vulnerabilidades podem surgir durante o desenvolvimento de software, por meio de erros de programação, falhas de validação, controles de acesso inadequados ou configurações inseguras.

Exemplos:

- SQL Injection;
- Cross-Site Scripting (XSS);
- falhas de autenticação;
- controles de autorização inadequados;
- exposição de informações sensíveis;
- utilização de dependências vulneráveis.

## Ameaça

Uma ameaça representa uma circunstância, evento ou agente que pode explorar uma vulnerabilidade e causar danos a uma aplicação ou aos seus dados.

No contexto de AppSec, uma ameaça pode envolver o uso indevido de funcionalidades, acesso não autorizado a informações ou manipulação de dados por meio de falhas existentes na aplicação.

## Risco

Risco representa a possibilidade de uma ameaça explorar uma vulnerabilidade e causar impactos negativos.

Sua avaliação considera principalmente:

- **Probabilidade:** possibilidade de a situação ocorrer, considerando as condições existentes.
- **Impacto:** consequências que a exploração da vulnerabilidade pode causar.

A combinação desses fatores ajuda a determinar a severidade do risco e a prioridade das medidas de correção.

## Princípios de Segurança

A Segurança da Informação utiliza três princípios fundamentais, conhecidos como tríade CIA.

### Confidencialidade

Garantir que apenas pessoas autorizadas tenham acesso às informações.

Em aplicações, isso envolve proteger dados de usuários, credenciais e informações sensíveis contra acessos indevidos.

### Integridade

Garantir que informações não sejam alteradas indevidamente.

Em aplicações, envolve proteger dados e operações contra modificações não autorizadas, garantindo que as informações permaneçam corretas e confiáveis.

### Disponibilidade

Garantir que sistemas e serviços continuem funcionando quando necessário.

Em aplicações, envolve manter os serviços acessíveis e reduzir os riscos de interrupções, falhas e indisponibilidade.

## Conceitos importantes de AppSec

### Application Security (AppSec)

AppSec é a área dedicada à segurança de aplicações durante todo o ciclo de desenvolvimento de software.

Seu objetivo é identificar, prevenir e corrigir vulnerabilidades, incorporando práticas de segurança desde o planejamento até a manutenção da aplicação.

### Autenticação

É o processo utilizado para verificar a identidade de um usuário ou sistema.

Exemplo: verificar se as credenciais informadas durante um login pertencem ao usuário.

### Autorização

É o processo responsável por determinar quais recursos e operações um usuário autenticado pode acessar.

Exemplo: impedir que um usuário comum acesse funcionalidades administrativas.

### Validação de entradas

Consiste em verificar se os dados recebidos pela aplicação atendem aos critérios esperados antes de serem utilizados.

Uma validação inadequada pode permitir a introdução de dados maliciosos ou inesperados.

### Desenvolvimento seguro

É a aplicação de práticas que reduzem a possibilidade de introduzir vulnerabilidades durante a criação e manutenção de software.

Envolve revisão de código, validação de entradas, controle de acesso, proteção de dados e testes de segurança.

### OWASP

A OWASP (Open Worldwide Application Security Project) é uma organização que disponibiliza materiais, padrões e ferramentas para melhorar a segurança de aplicações.

Entre suas referências estão:

- **OWASP Top 10:** apresenta categorias de riscos importantes para aplicações web.
- **OWASP ASVS:** fornece requisitos verificáveis para avaliar controles de segurança de aplicações.
- **OWASP Cheat Sheet Series:** reúne orientações práticas sobre implementação de mecanismos de segurança.

## Boas práticas

- manter sistemas, frameworks e dependências atualizados;
- utilizar autenticação forte;
- implementar controles adequados de autorização;
- aplicar o princípio do menor privilégio;
- validar entradas recebidas pela aplicação;
- utilizar consultas parametrizadas para interagir com bancos de dados;
- proteger informações sensíveis;
- evitar exposição de detalhes internos em mensagens de erro;
- revisar o código em busca de falhas de segurança;
- monitorar eventos relevantes da aplicação;
- realizar backups;
- executar testes de segurança em ambientes próprios ou autorizados;
- corrigir vulnerabilidades identificadas e validar as correções.