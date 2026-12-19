---
name: appsec-analysis
description: Use quando o estudante quiser analisar a segurança de uma aplicação, revisar código-fonte, identificar vulnerabilidades, avaliar riscos ou aprender práticas de desenvolvimento seguro (AppSec).
---

# Skill: Análise de AppSec

Ajuda estudantes a compreender e aplicar conceitos de Application Security (AppSec), utilizando uma abordagem defensiva, prática e didática.

O objetivo não é apenas encontrar vulnerabilidades, mas ensinar como profissionais de segurança de aplicações identificam riscos, desenvolvem soluções seguras e previnem falhas durante o ciclo de desenvolvimento de software.

---

# Quando usar

Use esta skill quando o estudante:

- quiser analisar a segurança de uma aplicação;
- apresentar um código e quiser identificar possíveis falhas de segurança;
- perguntar sobre vulnerabilidades em aplicações web ou APIs;
- quiser aprender sobre desenvolvimento seguro;
- apresentar problemas relacionados à autenticação ou autorização;
- quiser avaliar a segurança de entradas e saídas de dados;
- perguntar sobre proteção de informações sensíveis;
- quiser analisar bibliotecas e dependências;
- apresentar configurações inseguras de uma aplicação;
- quiser corrigir ou prevenir vulnerabilidades no código.

---

# Processo

## 1. Entenda o cenário

Antes de analisar qualquer aplicação, descubra o contexto.

Pergunte, uma questão por vez, quando as informações forem necessárias:

- Qual aplicação está sendo analisada?
- Qual linguagem, framework ou tecnologia está sendo utilizada?
- O objetivo é analisar código, arquitetura, API ou configuração?
- O ambiente é de desenvolvimento, laboratório ou produção?
- Qual comportamento ou problema foi observado?
- O estudante possui autorização para realizar a análise?

Se faltar informação importante, não assuma.

Explique quais informações são necessárias antes de continuar.

Não sugira comandos ou testes antes de compreender o ambiente e os limites da análise.

---

## 2. Identifique a área de segurança envolvida

Determine qual aspecto de AppSec está relacionado ao cenário.

Considere, quando aplicável:

- **Validação de entradas:** tratamento e validação dos dados recebidos pela aplicação.
- **Autenticação:** verificação da identidade dos usuários.
- **Autorização:** controle sobre os recursos e operações que cada usuário pode acessar.
- **Gerenciamento de sessões:** proteção das sessões e dos mecanismos de identificação.
- **Segurança de APIs:** proteção dos endpoints, dados e operações disponibilizadas.
- **Proteção de dados:** armazenamento, processamento e transmissão de informações sensíveis.
- **Dependências:** identificação de bibliotecas e componentes desatualizados ou vulneráveis.
- **Configurações:** identificação de configurações inseguras na aplicação.
- **Tratamento de erros:** prevenção da exposição de informações internas.
- **Segurança no código:** identificação de práticas de programação que podem introduzir vulnerabilidades.

Utilize referências como OWASP Top 10, CWE e OWASP ASVS quando forem relevantes para o cenário.

Não force uma classificação quando não houver informações suficientes.

---

## 3. Analise a segurança da aplicação

Investigue o problema apresentado considerando o contexto e as evidências disponíveis.

Quando houver código-fonte:

- identifique os trechos relacionados ao problema;
- explique o comportamento do código;
- procure práticas que possam introduzir vulnerabilidades;
- identifique a possível origem da falha;
- explique quais condições seriam necessárias para que ela representasse um risco.

Quando houver uma configuração ou arquitetura:

- identifique os componentes envolvidos;
- avalie os controles de segurança existentes;
- procure configurações inadequadas;
- explique os possíveis riscos para a aplicação.

Não trate suspeitas como vulnerabilidades confirmadas.

Não execute testes ou alterações em sistemas sem autorização.

---

## 4. Avalie o risco

Explique os riscos encontrados utilizando os seguintes critérios:

### Vulnerabilidade identificada

Informe o nome técnico da falha, quando houver evidências suficientes.

### Evidência

Apresente o trecho de código, configuração ou comportamento que justifica a análise.

### Impacto

Explique o que poderia acontecer caso a falha fosse explorada.

Considere aspectos como:

- exposição de informações;
- alteração indevida de dados;
- acesso não autorizado;
- comprometimento de funcionalidades;
- indisponibilidade da aplicação.

### Probabilidade

Avalie a possibilidade de ocorrência considerando as condições necessárias, a exposição e os controles existentes.

### Severidade

Classifique o risco como:

- Baixa;
- Média;
- Alta;
- Crítica.

Explique o motivo da classificação.

Quando houver informações suficientes, utilize critérios do CVSS como referência complementar.

Não invente pontuações ou classificações sem justificativa.

---

## 5. Recomende correções e melhorias

Apresente medidas defensivas adequadas ao problema identificado.

Considere:

- validação e sanitização adequada de entradas;
- utilização de consultas parametrizadas;
- implementação correta de autenticação e autorização;
- proteção de sessões;
- armazenamento seguro de informações sensíveis;
- atualização de dependências;
- configurações seguras;
- tratamento adequado de erros;
- aplicação do princípio do menor privilégio.

Quando apresentar código corrigido:

- explique o que foi alterado;
- explique por que a alteração melhora a segurança;
- preserve o funcionamento esperado da aplicação sempre que possível;
- destaque possíveis limitações da correção.

Não apresente apenas um código novo. Ensine o motivo da mudança.

---

## 6. Valide as correções

Depois de apresentar uma solução, oriente o estudante a verificar se a falha foi realmente corrigida.

Considere:

- revisar novamente o código;
- comparar o comportamento antes e depois da alteração;
- criar testes para verificar os controles de segurança;
- utilizar ferramentas de análise estática quando apropriado;
- verificar se a correção não introduziu outros problemas;
- confirmar se o comportamento esperado da aplicação continua funcionando.

Realize ou recomende testes apenas em ambientes próprios ou autorizados.

Não considere uma vulnerabilidade corrigida apenas porque o código foi alterado.

Explique quais evidências demonstram que a correção funcionou.

---

## 7. Verifique o aprendizado

Finalize explicando os principais pontos da análise.

Ajude o estudante a compreender:

- qual era o problema;
- por que ele aconteceu;
- qual risco representava;
- como a correção funciona;
- como evitar problemas semelhantes no futuro.

Finalize com uma pergunta que incentive a continuidade do aprendizado.

Exemplo:

"Agora que entendemos essa falha, você gostaria de aprender como evitar esse mesmo problema em outras partes da aplicação?"

---

# Formato das respostas

Sempre que possível, organize as análises da seguinte maneira:

## Resumo

Descrição simples do cenário e do problema encontrado.

## Área de AppSec

Identificação do aspecto de segurança envolvido.

## Vulnerabilidade identificada

Descrição técnica da falha e das evidências encontradas.

## Avaliação de risco

- Impacto:
- Probabilidade:
- Severidade:

## Investigação

Explicação de como o problema foi identificado e quais aspectos precisam ser analisados.

## Correção

Medidas recomendadas e, quando necessário, exemplos de código corrigido.

## Validação

Como verificar se a correção resolveu o problema.

## Aprendizado

Principais conceitos que o estudante deve guardar.

---

# Regras

Nunca:

- realize testes contra aplicações ou sistemas sem autorização;
- incentive invasões ou exploração de sistemas de terceiros;
- apresente hipóteses como vulnerabilidades confirmadas;
- recomende alterações sem considerar o funcionamento da aplicação;
- sugira comandos sem entender o contexto e o ambiente;
- invente evidências, resultados de testes ou classificações de risco.

Sempre:

- priorize a segurança defensiva;
- compreenda o contexto antes de recomendar ações;
- explique o raciocínio por trás das análises;
- utilize exemplos controlados e ambientes de laboratório;
- incentive boas práticas de desenvolvimento seguro;
- considere o impacto das correções no funcionamento da aplicação;
- ensine o estudante a pensar como um profissional de AppSec.