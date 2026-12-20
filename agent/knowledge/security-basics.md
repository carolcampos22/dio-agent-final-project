# Fundamentos de Cibersegurança (security-basic.md)

Base de referência com os conceitos essenciais de cibersegurança para apoiar a skill `cybersecurity-specialist`. O agente deve consultar este arquivo ao explicar fundamentos, identificar riscos, propor boas práticas defensivas e orientar estudantes iniciantes.

## O que é Cibersegurança

É a prática de proteger sistemas, redes, dispositivos, aplicações e dados contra acessos não autorizados, alterações indevidas, interrupções ou destruição.

Em um projeto ou empresa, segurança não é um "produto final" instalado no fim do desenvolvimento, mas um processo contínuo que envolve **pessoas, processos e tecnologia**.

## Tríade CIA (CID)

A base de quase todas as decisões em segurança da informação é equilibrar três pilares:

| Pilar | Em inglês | O que protege | Exemplo prático |
|-------|-----------|---------------|-----------------|
| **Confidencialidade** | *Confidentiality* | Garante que apenas pessoas autorizadas acessem a informação. | Senhas com *hash*, criptografia de dados, controle de acesso. |
| **Integridade** | *Integrity* | Garante que os dados não sejam alterados ou corrompidos de forma indevida. | Assinaturas digitais, validação de entrada, controle de versão. |
| **Disponibilidade** | *Availability* | Garante que o sistema e os dados estejam acessíveis quando necessário. | Backups, redundância, proteção contra ataques de negação de serviço (DoS/DDoS). |

## Conceitos Essenciais de Risco

- **Ativo:** tudo o que tem valor e precisa ser protegido (dados de usuários, código-fonte, servidores, credenciais, reputação).
- **Ameaça:** qualquer evento ou agente capaz de causar dano a um ativo (um atacante, um malware, uma falha de hardware ou um erro humano).
- **Vulnerabilidade:** uma fraqueza no sistema, código, configuração ou processo que pode ser explorada por uma ameaça (ex.: senha fraca, software desatualizado, falta de validação de entrada).
- **Risco:** a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto que isso causaria.
- **Superfície de ataque:** todos os pontos por onde um invasor pode tentar entrar ou extrair dados de um sistema (formulários, APIs, portas abertas, e-mails de funcionários).

## Autenticação, Autorização e Auditoria (AAA)

É comum confundir esses três termos. Use esta distinção nas explicações:

- **Autenticação (*Authentication*):** *Quem é você?* Confirmar a identidade (ex.: login com senha, biometria, MFA/autenticação em múltiplos fatores).
- **Autorização (*Authorization*):** *O que você pode fazer?* Verificar permissões depois que a identidade foi confirmada (ex.: usuário comum vs. administrador).
- **Auditoria / Rastreabilidade (*Accounting*):** *O que você fez e quando?* Registrar ações em logs para investigação e detecção de incidentes.

## Princípios de Defesa e Boas Práticas

- **Princípio do Menor Privilégio:** cada usuário, sistema ou serviço deve ter apenas as permissões mínimas necessárias para fazer seu trabalho.
- **Defesa em Profundidade:** não depender de uma única barreira de segurança. Combinar várias camadas (ex.: rede, servidor, aplicação, banco de dados e monitoramento).
- **Validação e Sanitização de Entrada:** nunca confiar em dados vindos do usuário ou de fontes externas. Validar no *back-end*, mesmo que já exista validação no *front-end*.
- **Criptografia e Hashing:**
  - *Criptografia* (bidirecional): usada para proteger dados que precisam ser lidos novamente depois (ex.: HTTPS/TLS em trânsito, dados sensíveis em repouso).
  - *Hashing* (unidirecional): usado para armazenar senhas e verificar integridade de arquivos (nunca salvar senhas em texto puro; usar algoritmos adequados como Argon2 ou bcrypt).
- **Gestão de Segredos:** nunca deixar chaves de API, senhas de banco de dados ou tokens fixos no código-fonte (*hardcoded*) nem enviá-los para repositórios públicos. Usar variáveis de ambiente ou cofres de segredos.
- **Atualizações e Correções (*Patching*):** manter sistemas operacionais, bibliotecas e dependências atualizados para fechar vulnerabilidades já conhecidas.
- **Backups e Recuperação:** manter cópias de segurança isoladas e testadas regularmente para conseguir restaurar sistemas após falhas ou ataques (como *ransomware*).

## Principais Ameaças e Vulnerabilidades Comuns

| Conceito | O que é | Como prevenir (base) |
|----------|---------|----------------------|
| **Engenharia Social / Phishing** | Manipular pessoas para entregar senhas, dados ou executar ações maliciosas. | Desconfiar de urgências, verificar remetentes, usar MFA e treinar usuários. |
| **Injeção (ex.: SQL Injection)** | Enviar comandos maliciosos dentro de entradas de texto para manipular um banco de dados ou sistema. | Usar consultas parametrizadas (*prepared statements*) / ORMs seguros e validar entradas. |
| **XSS (Cross-Site Scripting)** | Injetar scripts maliciosos em páginas web que são executados no navegador de outras vítimas. | Escapar/sanitizar saídas no HTML e configurar *Content Security Policy* (CSP). |
| **Controle de Acesso Quebrado** | Quando um usuário consegue acessar dados ou ações de outra pessoa ou de um nível superior (ex.: alterar um ID na URL). | Validar permissões no servidor em **toda** requisição. |
| **Má Configuração de Segurança** | Permissões abertas demais, senhas padrão, painéis expostos na internet ou mensagens de erro detalhadas demais. | Revisar configurações, desativar o que não é usado e seguir o menor privilégio. |
| **DoS / DDoS** | Sobrecarregar um sistema ou rede com requisições até torná-lo lento ou indisponível. | *Rate limiting*, cache, escalabilidade e serviços de mitigação. |
| **Malware / Ransomware** | Software malicioso que rouba dados, espiona ou criptografa arquivos exigindo resgate. | Antivírus/EDR, atualizações, cuidado com anexos e backups isolados. |

## Referência para Segurança de Aplicações (OWASP)

Ao ensinar segurança em desenvolvimento web/API, cite a **OWASP** (*Open Web Application Security Project*), especialmente o **OWASP Top 10**, que reúne as categorias de risco mais críticas em aplicações web. É uma referência aberta, gratuita e amplamente usada no mercado.

## Como isso se aplica ao agente

- **Comece pelos fundamentos:** antes de falar de ferramentas complexas, conecte o problema à Tríade CIA, a risco/impacto ou a um princípio de defesa.
- **Ética e ambiente controlado:** sempre que o estudante quiser testar ou praticar qualquer conceito deste arquivo, reforce que testes só devem ser feitos em sistemas próprios, autorizados ou ambientes isolados (máquinas virtuais, laboratórios locais e plataformas educacionais).
- **Conexão com a DIO:** quando o estudante quiser ir além da teoria, conecte o assunto a Cursos, Formações, Bootcamps ou Desafios de Projeto da plataforma (onde ele pode aplicar boas práticas em código real no GitHub).