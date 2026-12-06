<div align="center">

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="CrowdStrike NG-SIEM Knowledge Base — Polar Azimuth Threat Interceptor &amp; Falcon LogScale CQL Compass" src="./assets/hero-dark.svg" width="840" height="384" />
  </picture>
</p>

<p align="center">
  <a href="#live-session"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-live-session-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-live-session-light.svg" /><img alt="LIVE SESSION — Casos CQL demonstrados" src="./assets/nav-live-session-dark.svg" width="174" height="30" /></picture></a>&nbsp;<a href="#regras-de-detecção"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-detection-rules-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-detection-rules-light.svg" /><img alt="DETECTION RULES — Endpoint, Identity e Network" src="./assets/nav-detection-rules-dark.svg" width="174" height="30" /></picture></a> <a href="#arquivos-de-lookup"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-lookups-csv-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-lookups-csv-light.svg" /><img alt="LOOKUPS CSV — Enriquecimento de eventos" src="./assets/nav-lookups-csv-dark.svg" width="174" height="30" /></picture></a>&nbsp;<a href="#como-usar"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-como-usar-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-como-usar-light.svg" /><img alt="COMO USAR — Pré-requisitos e implementação" src="./assets/nav-como-usar-dark.svg" width="174" height="30" /></picture></a>
</p>

</div>

<p align="center">
  <a id="sobre"></a>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-sobre-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/sec-sobre-light.svg" />
    <img alt="SEC-01 // SOBRE &amp; ANATOMIA CQL — FALCON LOGSCALE · SOC READY" src="./assets/sec-sobre-dark.svg" width="840" height="34" />
  </picture>
</p>

Este repositório é uma **central de conhecimento** dedicada ao **CrowdStrike Falcon NG-SIEM**, contendo regras de detecção avançadas escritas em **CrowdStrike Query Language (CQL)** e arquivos de lookup para enriquecimento de eventos. O conteúdo foi desenvolvido com foco em cenários reais de **threat hunting** e **detection engineering**, combinando `ioc:lookup()`, `match("user-agent-blacklist.csv")` e padrões cirúrgicos `RunMRU` para transformar ruído bruto em alertas acionáveis para o SOC.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/about-cql-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/about-cql-light.svg" />
    <img alt="Anatomia de Execução CQL ao Vivo — Pipe-Flow Dissector em 5 estágios e Filtro Sinal/Ruído Falcon LogScale" src="./assets/about-cql-dark.svg" width="840" height="346" />
  </picture>
</p>

#### Destaques

- **Regras de Alta Fidelidade** — Desenvolvidas para minimizar falsos positivos e gerar contexto acionável para o SOC
- **Multi-vetor** — Cobertura integrada de telemetria de endpoint (EDR), identidade (Entra ID) e rede/perímetro (VPN)
- **Produção-Ready** — Consultas testadas, estruturadas e prontas para homologação e conversão em Correlation Rules
- **Documentação Rica** — Cada regra e lookup inclui comentários detalhados, lógica de risco e mapeamento MITRE ATT&CK

<p align="center">
  <a id="live-session"></a>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-live-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/sec-live-light.svg" />
    <img alt="SEC-02 // LIVE SESSION · CASOS CQL — T1133 · T1078 · T1547.001" src="./assets/sec-live-dark.svg" width="840" height="34" />
  </picture>
</p>

Consultas desenvolvidas e apresentadas durante **participação especial em live sobre CrowdStrike NG-SIEM** (*CrowdStrike LATAM Invited Session — Agosto 2025*), demonstrando casos de uso práticos de **Detection Engineering**. Consulte também as [notas completas da sessão](live-sessions/ng-siem-presentation-2025/README.md).

#### Casos Demonstrados

| Case | Regra | Estratégia | Fonte de Dados | MITRE ATT&CK |
|------|-------|------------|----------------|--------------|
| `01` | [VPN Malicious IP](live-sessions/ng-siem-presentation-2025/case-01-vpn-malicious-ip.cql) | Correlação com IOCs | Checkpoint Connectra VPN | `T1133` |
| `02` | [Entra ID Suspicious Behavior](live-sessions/ng-siem-presentation-2025/case-02-entra-id-suspicious.cql) | Classificação Contextual | Microsoft Entra ID + Lookup CSV | `T1078` |
| `03` | [ClickFix LummaStealer](live-sessions/ng-siem-presentation-2025/case-03-clickfix-lummastealer.cql) | Precisão Cirúrgica | CrowdStrike Falcon EDR (`RunMRU`) | `T1547.001` |

#### Estratégias de Detecção

| Estratégia | Descrição | Aplicação |
|------------|-----------|-----------|
| **Correlação com IOCs** | Enriquecimento de eventos com threat intelligence (`ioc:lookup`) | VPN + IP Malicioso (`Case 01`) |
| **Classificação Contextual** | Análise multi-dimensional (MFA, geo, Conditional Access, User-Agent) para scoring de risco | Login Entra ID (`Case 02`) |
| **Precisão Cirúrgica** | Detecção de TTPs específicas de evasão e manipulação de registro `RunMRU` | ClickFix / LummaStealer (`Case 03`) |

<p align="center">
  <a id="regras-de-detecção"></a>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-regras-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/sec-regras-light.svg" />
    <img alt="SEC-03 // REGRAS &amp; LOOKUPS — ENDPOINT · IDENTITY · 25 UA CSV" src="./assets/sec-regras-dark.svg" width="840" height="34" />
  </picture>
</p>

Estrutura organizada por domínio para contribuição e manutenção de novas regras CQL (consulte o [guia de padronização e criticidade](detection-rules/README.md)):

| Categoria | Descrição | Fontes de Dados |
|-----------|-----------|-----------------|
| [Endpoint](detection-rules/endpoint/) | Detecções baseadas em telemetria EDR | CrowdStrike Falcon Sensor |
| [Identity](detection-rules/identity/) | Detecções de comportamento de identidade | Microsoft Entra ID, Okta |
| [Network](detection-rules/network/) | Detecções de rede e perímetro | VPN, Firewall, Proxy |

#### <a id="arquivos-de-lookup"></a>Arquivos de Lookup

Os arquivos de lookup são utilizados via operador `match()` no LogScale CQL para enriquecer eventos com contexto e severidade (veja detalhes em [lookups/README.md](lookups/README.md)):

| Arquivo | Descrição | Colunas | Uso |
|---------|-----------|---------|-----|
| [user-agent-blacklist.csv](lookups/user-agent-blacklist.csv) | Lista curada de 25 User-Agents maliciosos | `Vendor.properties.userAgent`, `Category`, `Severity` | Detecção de ferramentas ofensivas, password spraying, AiTM, cryptojacking, traitorware e TeamFiltration |

<p align="center">
  <a id="como-usar"></a>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/sec-uso-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/sec-uso-light.svg" />
    <img alt="SEC-04 // COMO USAR NO NG-SIEM — UPLOAD → TESTE → CORRELATION" src="./assets/sec-uso-dark.svg" width="840" height="34" />
  </picture>
</p>

#### Pré-requisitos

- Acesso ao **CrowdStrike Falcon NG-SIEM**
- Fontes de dados configuradas conforme a regra desejada (Checkpoint Connectra VPN, Microsoft Entra ID ou CrowdStrike Falcon Sensor)

#### Implementação

1. **Upload dos Lookups**

   ```text
   Console NG-SIEM → Settings → Lookup Files → Upload
   ```

   Importe [`lookups/user-agent-blacklist.csv`](lookups/user-agent-blacklist.csv) antes de executar regras dependentes de enriquecimento de User-Agent.

2. **Teste das Regras**
   - Copie o código CQL da regra desejada
   - Execute na interface de busca com período limitado
   - Valide os resultados e ajuste exclusões/thresholds antes de criar alertas

3. **Criação de Correlation Rules**
   - Após validação, crie uma Correlation Rule no NG-SIEM
   - Configure janelas de agregação e thresholds apropriados ao ambiente
   - Defina ações de resposta e severidade no fluxo do SOC

> **Importante:** Sempre execute as regras em ambiente de homologação antes de produção.

<details>
<summary>Estrutura do Repositório</summary>

```text
CrowdStrike-Knowledge-Base/
├── live-sessions/
│   └── ng-siem-presentation-2025/
│       ├── case-01-vpn-malicious-ip.cql
│       ├── case-02-entra-id-suspicious.cql
│       ├── case-03-clickfix-lummastealer.cql
│       └── README.md
├── detection-rules/
│   ├── endpoint/                  # Detecções de endpoint (EDR)
│   ├── identity/                  # Detecções de identidade
│   ├── network/                   # Detecções de rede e perímetro
│   └── README.md
├── lookups/
│   ├── user-agent-blacklist.csv   # 25 assinaturas de User-Agents maliciosos
│   └── README.md
├── assets/                        # Placas arquiteturais dual-theme (dark/light SVG)
├── scripts/                       # Gerador e verificador determinístico de assets
├── LICENSE
└── README.md
```

</details>

<details>
<summary>Roadmap, Contribuição &amp; Licença MIT</summary>

#### Roadmap

- [ ] Adicionar mais regras de detecção de endpoint
- [ ] Criar seção de threat hunting queries
- [ ] Adicionar dashboards e visualizações
- [ ] Documentar playbooks de resposta
- [ ] Expandir cobertura MITRE ATT&CK

#### Contribuindo

Contribuições são bem-vindas!

1. Fork este repositório
2. Crie uma branch para sua feature
3. Envie um Pull Request com descrição detalhada

#### Licença

Este projeto está licenciado sob a [MIT License](LICENSE).

</details>

<details>
<summary>Reproduzir e Verificar Assets Determinísticos</summary>

As placas SVG dual-theme (`assets/*-{dark,light}.svg`) são geradas localmente em Python stdlib sem dependências externas ou serviços de badges.

```bash
python3 scripts/build_assets.py && python3 scripts/check_assets.py
```

</details>

<div align="center">

<p align="center">
  <a href="https://github.com/NLx64"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-nlx64-profile-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-nlx64-profile-light.svg" /><img alt="NLX64 PROFILE — GitHub" src="./assets/nav-nlx64-profile-dark.svg" width="174" height="30" /></picture></a>&nbsp;<a href="https://nlx64.github.io"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-research-lab-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-research-lab-light.svg" /><img alt="RESEARCH LAB — nlx64.github.io" src="./assets/nav-research-lab-dark.svg" width="174" height="30" /></picture></a> <a href="https://github.com/NLx64/CyberSec-Skills"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-cybersec-skills-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-cybersec-skills-light.svg" /><img alt="CYBERSEC-SKILLS — Open Defensive Skills" src="./assets/nav-cybersec-skills-dark.svg" width="174" height="30" /></picture></a>&nbsp;<a href="https://www.linkedin.com/in/nathan-ferreira-067035193/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/nav-linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/nav-linkedin-light.svg" /><img alt="LINKEDIN — Nathan Ferreira" src="./assets/nav-linkedin-dark.svg" width="174" height="30" /></picture></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img alt="NLx64 — CrowdStrike NG-SIEM Knowledge Base · LogScale CQL Footer" src="./assets/footer-dark.svg" width="840" height="56" />
  </picture>
</p>

</div>
