# 🛡️ GuardAI: Agente Especialista em Cibersegurança e Análise de Vulnerabilidades

> Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformado em um mentor de cibersegurança que analisa vulnerabilidades, avalia riscos e ensina boas práticas defensivas como um profissional.

O **GuardAI** é um agente de IA focado em **Cibersegurança** e **Segurança de Aplicações (AppSec)**. Em vez de apenas entregar respostas prontas ou comandos soltos, ele entende o contexto, coleta informações sobre o cenário, avalia **impacto, probabilidade e severidade** e guia o estudante tanto na correção de vulnerabilidades quanto nos primeiros passos da carreira em segurança.

Nenhum modelo de IA foi treinado ou ajustado (fine-tuning): toda a especialização do agente foi construída **apenas com arquivos de texto em Markdown** (`persona`, `knowledge`, `SKILL.md` e `AGENTS.md`).

---

## 🎯 Especialização e por que foi criada

Chatbots genéricos costumam responder dúvidas de segurança de forma direta e superficial — muitas vezes entregando correções sem entender a arquitetura do projeto ou sem explicar o risco real.

A especialização **GuardAI** foi criada para resolver isso, fazendo o agente atuar com mentalidade profissional e didática:
- **Pergunta antes de agir:** coleta informações sobre o cenário antes de sugerir qualquer correção ou comando.
- **Analisa com método:** explica o conceito com analogias simples, comenta casos reais e deixa claro o risco e o impacto da falha.
- **Foco defensivo e ético:** orienta correções práticas, prevenção e testes exclusivamente em ambientes controlados (como máquinas virtuais e laboratórios locais).
- **Apoio de carreira:** orienta quem está começando na área sobre base de estudos, portfólio e primeiro estágio ou vaga.

---

## 🛠️ O que foi criado e alterado

Abaixo estão os arquivos adicionados ou ajustados a partir do repositório base `dio-agent`:

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| `skills/cybersecurity-specialist/SKILL.md` | Novo | Skill principal do agente. Define o roteiro passo a passo para ensinar conceitos, analisar riscos/vulnerabilidades, sugerir prevenção, indicar materiais gratuitos e orientar início de carreira. |
| `skills/cybersecurity-specialist/README.md` | Novo | Documentação humana explicando o objetivo e o fluxo da skill. |
| `agent/knowledge/security-basic.md` | Novo | Base de referência com os fundamentos de segurança: Tríade CIA (Confidencialidade, Integridade e Disponibilidade), conceitos de risco (ativo, ameaça, vulnerabilidade, superfície de ataque), AAA, boas práticas defensivas e referência à OWASP. |
| `agent/persona.md` | Alterado | Adicionado trecho ajustando o tom e o comportamento do agente para atuar como mentor de cibersegurança (analítico, ético, didático e focado em defesa). |
| `AGENTS.md` | Alterado | Adicionada a linha da nova skill na tabela de skills para que o harness saiba quando acioná-la automaticamente. |

---

## ✨ Melhoria escolhida

Além de reproduzir o caminho base do desafio (especializar o agente com skill, knowledge, persona e `AGENTS.md`), o **GuardAI** inclui como melhoria uma **trilha integrada de início de carreira em cibersegurança** dentro da própria skill, ajudando estudantes que estão começando do zero a entender:
- Qual área seguir (Blue Team, Red Team, AppSec, Cloud Security, GRC);
- O que estudar primeiro (redes, Linux, programação, sistemas e nuvem);
- Como praticar em ambientes controlados e montar um portfólio no GitHub;
- Como se preparar para a primeira vaga ou estágio e evitar armadilhas comuns.

---

## 🚀 Como rodar o GuardAI no Harness

Você pode rodar o agente no **Hermes**, **Google Antigravity**, **Claude Code**, **Codex** ou **OpenCode**.

### 1️⃣ Instale um harness

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Baixe este repositório

- **Com Git:** no terminal, rode `git clone https://github.com/carolcampos22/dio-agent-final-project`
- **Sem Git:** clique em **Code** > **Download ZIP** e extraia a pasta.

### 3️⃣ Abra o harness dentro da pasta do projeto

> ⚠️ **Atenção:** abra o terminal (e execute o harness, como `hermes`) **dentro da pasta raiz do projeto** — onde está o arquivo `AGENTS.md`. Se for aberto em outro diretório, o agente não encontrará os arquivos de skill e conhecimento.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Especialista em Cibersegurança](skills/cybersecurity-specialist/SKILL.md) | Ensina conceitos, analisa vulnerabilidades, orienta prevenção e apoia início de carreira | "Analise esse login em Python e me diga os riscos." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 📝 Modelos de prompt para testar

**🔍 Análise de código vulnerável (AppSec)**
```text
Atue como especialista em AppSec. Analise este arquivo app.py de um laboratório meu.
Identifique possíveis vulnerabilidades, explique o risco e o impacto, cite a técnica relacionada (como MITRE ATT&CK / OWASP) e mostre como corrigir.
```

```text
Tenho um servidor Ubuntu em máquina virtual de laboratório que quero expor para testar um serviço web.
Antes de sugerir comandos, me faça as perguntas necessárias para entender o cenário e me ajude a identificar os riscos.
```

```text
Estou começando agora na área de cibersegurança e quero conseguir meu primeiro estágio.
Me ajude a entender por onde começar, o que estudar primeiro e como montar um portfólio prático.
```

## 💬 Sobre este projeto

Projeto desenvolvido a partir do DIO Agent como parte do desafio GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades da DIO.
