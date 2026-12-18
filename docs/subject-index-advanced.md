---
description: |
    An alphabetical subject index for the Zabbix Book, with links to the
    sections where each concept is explained or configured.
---

# Advanced — Subject index

Use this index to find concepts, configuration tasks, and troubleshooting
topics throughout the book. On the website, each locator is a link. In the
print edition, locators are rendered as page numbers.

<!-- This file is generated. Edit index/en.yml and run
     python3 tools/build_subject_index.py instead. -->

<nav class="subject-index-letters" aria-label="Subject index letters" markdown>
[A](#index-letter-a) · [B](#index-letter-b) · [C](#index-letter-c) · [D](#index-letter-d) · [E](#index-letter-e) · [F](#index-letter-f) · [H](#index-letter-h) · [I](#index-letter-i) · [J](#index-letter-j) · [K](#index-letter-k) · [L](#index-letter-l) · [M](#index-letter-m) · [N](#index-letter-n) · [O](#index-letter-o) · [P](#index-letter-p) · [Q](#index-letter-q) · [R](#index-letter-r) · [S](#index-letter-s) · [T](#index-letter-t) · [U](#index-letter-u) · [V](#index-letter-v) · [W](#index-letter-w) · [Z](#index-letter-z)
</nav>

<div class="subject-index" markdown>

## A {#index-letter-a}

- <span id="index-active-directory"></span>**Active Directory**
    - *See* [LDAP](#index-ldap)
- <span id="index-alert-scripts"></span>**alert scripts**
    - [creating custom scripts](ch07-zabbix-alerts/scripts.md){ .index-target }
    - *See also* [alerting](#index-alerting)
- <span id="index-alerting"></span>**alerting**
    - <span id="index-alerting-custom-scripts"></span>[custom scripts](ch07-zabbix-alerts/scripts.md){ .index-target }
- <span id="index-api"></span>**API**
    - *See* [Zabbix API](#index-zabbix-api)
- <span id="index-api-tokens"></span>**API tokens**
    - [creating API tokens](ch12-zabbix-api/API basics.md#creating-an-api-token){ .index-target }
    - [sending bearer tokens](ch12-zabbix-api/API basics.md#sending-the-token){ .index-target }
    - *See also* [Zabbix API](#index-zabbix-api), [Zabbix MCP server](#index-zabbix-mcp-server)
- <span id="index-apm"></span>**APM**
    - *See* [OpenTelemetry](#index-opentelemetry)
- <span id="index-application-performance-monitoring"></span>**application performance monitoring**
    - *See* [OpenTelemetry](#index-opentelemetry)
- <span id="index-approle"></span>**AppRole**
    - *See* [Vault, AppRole](#index-vault-approle)
- <span id="index-automated-pdf-reports"></span>**automated PDF reports**
    - [configuring PDF report generation](ch11-zabbix-visualisation/automated-pdf-reports.md){ .index-target }[](ch11-zabbix-visualisation/automated-pdf-reports.md#conclusion){ .index-range-end }
    - *See also* [reports](#index-reports), [Zabbix web service](#index-zabbix-web-service)

## B {#index-letter-b}

- <span id="index-backups"></span>**backups**
    - <span id="index-backups-clickhouse"></span>[backing up ClickHouse](ch13-advanced-security/storing-data-in-clickhousedb.md#backups){ .index-target }
- <span id="index-browser-items"></span>**browser items**
    - [configuring browser monitoring](ch04-zabbix-collecting-data/browser.md){ .index-target }[](ch04-zabbix-collecting-data/browser.md#conclusion){ .index-range-end }
    - <span id="index-browser-items-screenshots"></span>[capturing and storing screenshots](ch04-zabbix-collecting-data/browser.md#capturing-and-storing-screenshots){ .index-target }
    - <span id="index-browser-items-webdriver"></span>[configuring the WebDriver endpoint](ch04-zabbix-collecting-data/browser.md#architectural-requirements-setting-up-the-webdriver-endpoint){ .index-target }
    - *See also* [web monitoring](#index-web-monitoring)

## C {#index-letter-c}

- <span id="index-cep"></span>**CEP**
    - *See* [complex event processing](#index-complex-event-processing)
- <span id="index-chrony"></span>**Chrony**
    - *See* [time synchronisation](#index-time-synchronisation)
- <span id="index-clickhouse"></span>**ClickHouse**
    - [storing Zabbix data](ch13-advanced-security/storing-data-in-clickhousedb.md){ .index-target }
    - <span id="index-clickhouse-apm-telemetry"></span>[storing APM telemetry](ch04-zabbix-collecting-data/telemetry.md#how-apm-works-in-zabbix){ .index-target }
    - <span id="index-clickhouse-history-storage"></span>[configuring item history storage](ch13-advanced-security/storing-data-in-clickhousedb.md#configuring-zabbix){ .index-target }
    - <span id="index-clickhouse-retention"></span>[configuring retention and partitioning](ch13-advanced-security/storing-data-in-clickhousedb.md#configuring-retention-and-partitioning){ .index-target }
    - <span id="index-clickhouse-troubleshooting"></span>[troubleshooting history storage](ch13-advanced-security/storing-data-in-clickhousedb.md#troubleshooting){ .index-target }
- <span id="index-complex-event-processing"></span>**complex event processing**
    - [configuring CEP rules](ch07-zabbix-alerts/cep.md){ .index-target }
    - <span id="index-complex-event-processing-cause-and-symptoms"></span>[grouping causes and symptoms](ch07-zabbix-alerts/cep.md#cause-and-symptoms-grouping){ .index-target }
    - <span id="index-complex-event-processing-sliding-windows"></span>[processing sliding time windows](ch07-zabbix-alerts/cep.md#sliding-time-windows){ .index-target }
    - *See also* [alerting](#index-alerting), [triggers](#index-triggers)
- <span id="index-containers"></span>**containers**
    - <span id="index-containers-podman-setup"></span>[preparing rootless Podman](ch00-getting-started/preparation.md#preparing-the-system-for-running-containers-using-podman){ .index-target }
    - <span id="index-containers-proxy-deployment"></span>[deploying proxies with Quadlet](ch03-zabbix-proxies/proxies-as-container.md#setting-up-containers){ .index-target }
    - <span id="index-containers-upgrading-proxies"></span>[upgrading proxy containers](ch03-zabbix-proxies/proxies-as-container.md#upgrading-our-containers){ .index-target }
    - <span id="index-containers-web-service-deployment"></span>[running the web service as a container](ch03-zabbix-proxies/web-services.md#installing-the-zabbix-web-service-as-a-container){ .index-target }
    - *See also* [Zabbix proxy](#index-zabbix-proxy), [Zabbix web service](#index-zabbix-web-service)
- <span id="index-context-macros"></span>**context macros**
    - *See* [user macros, context macros](#index-user-macros-context-macros)

## D {#index-letter-d}

- <span id="index-database"></span>**database**
    - <span id="index-database-odbc-monitoring"></span>[monitoring with ODBC](ch04-zabbix-collecting-data/database-odbc.md){ .index-target }
- <span id="index-database-partitioning"></span>**database partitioning**
    - *See also* [ClickHouse, retention](#index-clickhouse-retention)
- <span id="index-dependent-items"></span>**dependent items**
    - <span id="index-dependent-items-lld-lookup-keys"></span>[designing discovery and item payloads](ch16-zabbix-real-world-examples/filter-lld-without-jsonpath.md#the-two-approaches){ .index-target }
    - *See also* [low-level discovery](#index-low-level-discovery)

## E {#index-letter-e}

- <span id="index-external-authentication"></span>**external authentication**
    - <span id="index-external-authentication-http"></span>[HTTP authentication](ch02-zabbix-installation/http.md){ .index-target }[](ch02-zabbix-installation/http.md#conclusion){ .index-range-end }
    - <span id="index-external-authentication-ldap"></span>[LDAP and Active Directory](ch02-zabbix-installation/ldap-ad.md){ .index-target }[](ch02-zabbix-installation/ldap-ad.md#conclusion){ .index-range-end }
    - <span id="index-external-authentication-saml"></span>[SAML authentication](ch02-zabbix-installation/saml.md){ .index-target }[](ch02-zabbix-installation/saml.md#conclusion){ .index-range-end }

## F {#index-letter-f}

- <span id="index-firewalls"></span>**firewalls**
    - [configuring the host firewall](ch00-getting-started/Requirements.md#firewall){ .index-target }
- <span id="index-frontend-scripts"></span>**frontend scripts**
    - [creating](ch09-zabbix-extending/frontend-scripts.md){ .index-target }[](ch09-zabbix-extending/frontend-scripts.md#conclusion){ .index-range-end }

## H {#index-letter-h}

- <span id="index-high-availability"></span>**high availability**
    - [configuring Zabbix server HA](ch01-zabbix-components/ha-setup.md){ .index-target }[](ch01-zabbix-components/ha-setup.md#conclusion){ .index-range-end }
    - <span id="index-high-availability-frontend-failover"></span>[configuring Keepalived](ch01-zabbix-components/ha-setup.md#setting-up-keepalived){ .index-target }
    - *See also* [proxy groups](#index-proxy-groups)
- <span id="index-html-visualisation"></span>**HTML visualisation**
    - [displaying HTML in the Item history widget](ch16-zabbix-real-world-examples/html-for-the-win.md){ .index-target }
    - [building custom tables](ch16-zabbix-real-world-examples/html-for-the-win.md#tables){ .index-target }

## I {#index-letter-i}

- <span id="index-ipmi"></span>**IPMI**
    - [understanding IPMI](ch04-zabbix-collecting-data/ipmi.md#understanding-ipmi){ .index-target }
    - [configuring an IPMI item](ch04-zabbix-collecting-data/ipmi.md#configuring-an-ipmi-item-in-zabbix){ .index-target }
    - [configuring IPMI pollers](ch04-zabbix-collecting-data/ipmi.md#configuring-ipmi-pollers){ .index-target }
    - *See also* [Redfish](#index-redfish)
- <span id="index-items"></span>**items**
    - <span id="index-items-browser"></span>[browser items](ch04-zabbix-collecting-data/browser.md){ .index-target }[](ch04-zabbix-collecting-data/browser.md#conclusion){ .index-range-end }
    - <span id="index-items-script"></span>[script items](ch04-zabbix-collecting-data/script.md){ .index-target }[](ch04-zabbix-collecting-data/script.md#conclusion){ .index-range-end }
    - <span id="index-items-telemetry-query"></span>[querying telemetry as item values](ch04-zabbix-collecting-data/telemetry.md#telemetry-query-items-in-brief){ .index-target }
    - *See also* [Zabbix agent](#index-zabbix-agent), [database](#index-database), [IPMI](#index-ipmi), [JMX](#index-jmx), [SNMP](#index-snmp)

## J {#index-letter-j}

- <span id="index-java-gateway"></span>**Java Gateway**
    - [configuring for JMX monitoring](ch04-zabbix-collecting-data/jmx.md#configuring-zabbix-and-the-java-gateway){ .index-target }
- <span id="index-java-management-extensions"></span>**Java Management Extensions**
    - *See* [JMX](#index-jmx)
- <span id="index-jmx"></span>**JMX**
    - [monitoring Java applications](ch04-zabbix-collecting-data/jmx.md){ .index-target }[](ch04-zabbix-collecting-data/jmx.md#conclusion){ .index-range-end }
    - <span id="index-jmx-jolokia"></span>[monitoring JMX through Jolokia](ch04-zabbix-collecting-data/jmx.md#monitoring-jmx-through-jolokia){ .index-target }
- <span id="index-jolokia"></span>**Jolokia**
    - *See* [JMX, Jolokia](#index-jmx-jolokia)
- <span id="index-jsonpath"></span>**JSONPath**
    - [using LLD macros as lookup keys](ch16-zabbix-real-world-examples/filter-lld-without-jsonpath.md#approach-b-lld-macro-as-lookup-key-the-recommended-pattern){ .index-target }
    - *See also* [low-level discovery](#index-low-level-discovery)
- <span id="index-just-in-time-provisioning"></span>**just-in-time provisioning**
    - *See* [LDAP, provisioning](#index-ldap-provisioning)

## K {#index-letter-k}

- <span id="index-keepalived"></span>**Keepalived**
    - *See* [high availability, frontend failover](#index-high-availability-frontend-failover)

## L {#index-letter-l}

- <span id="index-ldap"></span>**LDAP**
    - [configuring LDAP and Active Directory authentication](ch02-zabbix-installation/ldap-ad.md){ .index-target }[](ch02-zabbix-installation/ldap-ad.md#conclusion){ .index-range-end }
    - <span id="index-ldap-provisioning"></span>[configuring just-in-time user provisioning](ch02-zabbix-installation/ldap-ad.md#just-in-time-user-provisioning){ .index-target }
    - *See also* [external authentication](#index-external-authentication)
- <span id="index-lld"></span>**LLD**
    - *See* [low-level discovery](#index-low-level-discovery)
- <span id="index-low-level-discovery"></span>**low-level discovery**
    - <span id="index-low-level-discovery-custom"></span>[custom LLD](ch08-zabbix-lld/custom.md){ .index-target }[](ch08-zabbix-lld/custom.md#conclusion){ .index-range-end }
    - <span id="index-low-level-discovery-dependent-items"></span>[LLD with dependent items](ch08-zabbix-lld/lld-with-dependent-items.md){ .index-target }[](ch08-zabbix-lld/lld-with-dependent-items.md#conclusion){ .index-range-end }
    - <span id="index-low-level-discovery-filtering"></span>[filtering discovered objects](ch08-zabbix-lld/lld-with-dependent-items.md#creating-a-low-level-discovery-lld-filter){ .index-target }
    - <span id="index-low-level-discovery-json-payload-design"></span>[using LLD macros as lookup keys](ch16-zabbix-real-world-examples/filter-lld-without-jsonpath.md#json-payload-design){ .index-target }
    - <span id="index-low-level-discovery-nested-discovery"></span>[configuring nested discovery prototypes](ch08-zabbix-lld/nested-lld.md){ .index-target }
    - [using nested LLD on host prototypes](ch08-zabbix-lld/nested-lld.md#nested-lld-on-discovered-hosts-host-prototypes){ .index-target }
    - <span id="index-low-level-discovery-snmp"></span>[SNMP LLD](ch08-zabbix-lld/snmp-lld.md){ .index-target }[](ch08-zabbix-lld/snmp-lld.md#conclusion){ .index-range-end }

## M {#index-letter-m}

- <span id="index-master-items"></span>**master items**
    - *See* [dependent items](#index-dependent-items)
- <span id="index-mcp"></span>**MCP**
    - *See* [Zabbix MCP server](#index-zabbix-mcp-server)
- <span id="index-microsoft-entra-id"></span>**Microsoft Entra ID**
    - *See* [SAML, Microsoft Entra ID](#index-saml-microsoft-entra-id)
- <span id="index-model-context-protocol"></span>**Model Context Protocol**
    - *See* [Zabbix MCP server](#index-zabbix-mcp-server)

## N {#index-letter-n}

- <span id="index-nested-lld"></span>**nested LLD**
    - *See* [low-level discovery, nested discovery](#index-low-level-discovery-nested-discovery)

## O {#index-letter-o}

- <span id="index-odbc"></span>**ODBC**
    - [database monitoring](ch04-zabbix-collecting-data/database-odbc.md){ .index-target }
    - <span id="index-odbc-discovery"></span>[discovering database objects](ch04-zabbix-collecting-data/database-odbc.md#low-level-discovery-with-odbc){ .index-target }
    - <span id="index-odbc-driver-setup"></span>[installing ODBC drivers](ch04-zabbix-collecting-data/database-odbc.md#driver-selection-and-installation){ .index-target }
    - [validating the ODBC stack](ch04-zabbix-collecting-data/database-odbc.md#validating-the-stack-before-touching-zabbix){ .index-target }
    - <span id="index-odbc-item-design"></span>[choosing scalar or bulk queries](ch04-zabbix-collecting-data/database-odbc.md#item-design-two-keys-different-philosophies){ .index-target }
    - <span id="index-odbc-performance"></span>[tuning queries and pollers](ch04-zabbix-collecting-data/database-odbc.md#operational-discipline){ .index-target }
    - *See also* [database](#index-database)
- <span id="index-openbao"></span>**OpenBao**
    - *See* [Vault](#index-vault)
- <span id="index-opentelemetry"></span>**OpenTelemetry**
    - [understanding the APM data paths](ch04-zabbix-collecting-data/telemetry.md#how-apm-works-in-zabbix){ .index-target }
    - <span id="index-opentelemetry-collector-pipelines"></span>[using an OpenTelemetry Collector](ch04-zabbix-collecting-data/telemetry.md#alternative-opentelemetry-collector){ .index-target }
    - <span id="index-opentelemetry-data-sources"></span>[configuring global and component data sources](ch04-zabbix-collecting-data/telemetry.md#central-apm-storage-and-other-telemetry-data-sources){ .index-target }
    - <span id="index-opentelemetry-distributed-deployments"></span>[planning distributed telemetry storage](ch04-zabbix-collecting-data/telemetry.md#architecture-considerations-for-distributed-environments){ .index-target }
    - <span id="index-opentelemetry-latency-alerting"></span>[generating traces and alerting on span latency](ch04-zabbix-collecting-data/telemetry.md#lab-generate-traces-and-alert-on-span-latency){ .index-target }
    - <span id="index-opentelemetry-otlp-ingestion"></span>[receiving OTLP through a Zabbix proxy](ch04-zabbix-collecting-data/telemetry.md#1-proxy-configuration-receiving-otlp-data){ .index-target }
    - <span id="index-opentelemetry-otlp-transports"></span>[understanding OTLP/gRPC and OTLP/HTTP](ch04-zabbix-collecting-data/telemetry.md#understanding-otlp-and-grpc){ .index-target }
    - *See also* [ClickHouse](#index-clickhouse), [Telemetry query items](#index-telemetry-query-items)
- <span id="index-otlp"></span>**OTLP**
    - *See* [OpenTelemetry, OTLP ingestion](#index-opentelemetry-otlp-ingestion)

## P {#index-letter-p}

- <span id="index-permissions"></span>**permissions**
    - <span id="index-permissions-api-access"></span>[distinguishing API methods from object permissions](ch12-zabbix-api/API basics.md#api-methods-versus-object-permissions){ .index-target }
- <span id="index-podman"></span>**Podman**
    - *See* [containers](#index-containers)
- <span id="index-proxy-groups"></span>**proxy groups**
    - [configuring and managing](ch03-zabbix-proxies/proxy-groups.md){ .index-target }[](ch03-zabbix-proxies/proxy-groups.md#conclusion){ .index-range-end }
    - <span id="index-proxy-groups-agent-configuration"></span>[configuring agents for proxy groups](ch03-zabbix-proxies/proxy-groups.md#agent-configuration-rules){ .index-target }
    - <span id="index-proxy-groups-failover-and-load-balancing"></span>[understanding failover and load balancing](ch03-zabbix-proxies/proxy-groups.md#overview-and-core-concepts){ .index-target }
    - *See also* [high availability](#index-high-availability), [Zabbix proxy](#index-zabbix-proxy)

## Q {#index-letter-q}

- <span id="index-quadlet"></span>**Quadlet**
    - *See* [containers, proxy deployment](#index-containers-proxy-deployment)

## R {#index-letter-r}

- <span id="index-redfish"></span>**Redfish**
    - [understanding Redfish](ch04-zabbix-collecting-data/ipmi.md#introduction-to-redfish){ .index-target }
    - [testing with a simulator](ch04-zabbix-collecting-data/ipmi.md#testing-redfish-with-a-simulator){ .index-target }
    - [monitoring Redfish with Zabbix](ch04-zabbix-collecting-data/ipmi.md#monitoring-redfish-with-zabbix){ .index-target }
    - *See also* [IPMI](#index-ipmi)
- <span id="index-reports"></span>**reports**
    - <span id="index-reports-automated-pdf-reports"></span>[automated PDF reports](ch11-zabbix-visualisation/automated-pdf-reports.md){ .index-target }[](ch11-zabbix-visualisation/automated-pdf-reports.md#conclusion){ .index-range-end }

## S {#index-letter-s}

- <span id="index-saml"></span>**SAML**
    - [configuring authentication](ch02-zabbix-installation/saml.md){ .index-target }[](ch02-zabbix-installation/saml.md#conclusion){ .index-range-end }
    - <span id="index-saml-google-workspace"></span>[configuring Google Workspace](ch02-zabbix-installation/saml.md#google){ .index-target }
    - <span id="index-saml-microsoft-entra-id"></span>[configuring Microsoft Entra ID](ch02-zabbix-installation/saml.md#microsoft-entra-id-azure-ad){ .index-target }
    - *See also* [external authentication](#index-external-authentication)
- <span id="index-scheduled-reports"></span>**scheduled reports**
    - *See* [automated PDF reports](#index-automated-pdf-reports)
- <span id="index-script-items"></span>**script items**
    - [creating and using](ch04-zabbix-collecting-data/script.md){ .index-target }[](ch04-zabbix-collecting-data/script.md#conclusion){ .index-range-end }
- <span id="index-secret-macros"></span>**secret macros**
    - *See* [user macros, secret macros](#index-user-macros-secret-macros)
- <span id="index-snmp"></span>**SNMP**
    - <span id="index-snmp-low-level-discovery"></span>[low-level discovery](ch08-zabbix-lld/snmp-lld.md){ .index-target }[](ch08-zabbix-lld/snmp-lld.md#conclusion){ .index-range-end }
- <span id="index-ssl"></span>**SSL**
    - *See* [TLS](#index-tls)
- <span id="index-system-requirements"></span>**system requirements**
    - [planning hardware and software requirements](ch00-getting-started/Requirements.md#requirements){ .index-target }

## T {#index-letter-t}

- <span id="index-telemetry-query-items"></span>**Telemetry query items**
    - [querying telemetry as regular item values](ch04-zabbix-collecting-data/telemetry.md#telemetry-query-items-in-brief){ .index-target }
    - [understanding timing and aggregation](ch04-zabbix-collecting-data/telemetry.md#understanding-query-timing-and-aggregation){ .index-target }
    - *See also* [OpenTelemetry](#index-opentelemetry), [items](#index-items)
- <span id="index-time-synchronisation"></span>**time synchronisation**
    - [configuring Chrony and time sources](ch00-getting-started/Requirements.md#time-server){ .index-target }
- <span id="index-tls"></span>**TLS**
    - <span id="index-tls-mcp-connections"></span>[enabling TLS on the MCP server](ch09-zabbix-extending/mcp-server.md#securing-the-connection-with-tls){ .index-target }
    - <span id="index-tls-vault-connections"></span>[verifying Vault TLS certificates](ch13-advanced-security/using-vault.md#tls-configuration){ .index-target }
- <span id="index-traces"></span>**traces**
    - *See* [OpenTelemetry](#index-opentelemetry)
- <span id="index-trigger-dependencies"></span>**trigger dependencies**
    - *See* [triggers, dependencies](#index-triggers-dependencies)
- <span id="index-triggers"></span>**triggers**
    - <span id="index-triggers-advanced-expressions"></span>[advanced expressions](ch05-zabbix-triggers/advanced-triggers.md){ .index-target }
    - <span id="index-triggers-dependencies"></span>[configuring trigger dependencies](ch05-zabbix-triggers/advanced-triggers.md#trigger-dependency){ .index-target }
    - <span id="index-triggers-flapping"></span>[reducing flapping with recovery expressions](ch05-zabbix-triggers/advanced-triggers.md#recovery-expression){ .index-target }
    - [reducing time-based trigger flapping](ch05-zabbix-triggers/advanced-triggers.md#reducing-flapping-even-more){ .index-target }
    - <span id="index-triggers-multiple-problem-events"></span>[generating multiple problem events](ch05-zabbix-triggers/advanced-triggers.md#multiple-problem-event-generation){ .index-target }
    - <span id="index-triggers-recovery-expressions"></span>[configuring recovery expressions](ch05-zabbix-triggers/advanced-triggers.md#recovery-expression){ .index-target }

## U {#index-letter-u}

- <span id="index-user-macros"></span>**user macros**
    - <span id="index-user-macros-context-macros"></span>[using context macros](ch05-zabbix-triggers/advanced-triggers.md#context-macros){ .index-target }
    - <span id="index-user-macros-secret-macros"></span>[resolving secrets from Vault](ch13-advanced-security/using-vault.md#using-vault-secrets-as-macros-in-zabbix){ .index-target }

## V {#index-letter-v}

- <span id="index-vault"></span>**Vault**
    - [storing Zabbix secrets](ch13-advanced-security/using-vault.md){ .index-target }[](ch13-advanced-security/using-vault.md#conclusion){ .index-range-end }
    - <span id="index-vault-approle"></span>[configuring AppRole authentication](ch13-advanced-security/using-vault.md#alternative-configure-approle-authentication-in-zabbix-80){ .index-target }
    - <span id="index-vault-secret-macros"></span>[using Vault secrets in macros](ch13-advanced-security/using-vault.md#using-vault-secrets-as-macros-in-zabbix){ .index-target }
    - <span id="index-vault-tls"></span>[securing Vault connections](ch13-advanced-security/using-vault.md#tls-configuration){ .index-target }
    - <span id="index-vault-troubleshooting"></span>[troubleshooting Vault integration](ch13-advanced-security/using-vault.md#troubleshooting){ .index-target }

## W {#index-letter-w}

- <span id="index-web-monitoring"></span>**web monitoring**
    - <span id="index-web-monitoring-browser-items"></span>[browser items](ch04-zabbix-collecting-data/browser.md){ .index-target }[](ch04-zabbix-collecting-data/browser.md#conclusion){ .index-range-end }
- <span id="index-webdriver"></span>**WebDriver**
    - *See* [browser items, WebDriver](#index-browser-items-webdriver)
- <span id="index-windows-monitoring"></span>**Windows monitoring**
    - <span id="index-windows-monitoring-autoregistration"></span>[setting Windows host metadata](ch15-windows/windows-zabbix-agent2-config-tips.md#metadata-and-autoregistration){ .index-target }
    - <span id="index-windows-monitoring-fleet-deployment"></span>[configuring and deploying Windows agents](ch15-windows/windows-zabbix-agent2-config-tips.md){ .index-target }

## Z {#index-letter-z}

- <span id="index-zabbix-agent"></span>**Zabbix agent**
    - <span id="index-zabbix-agent-windows-fleet-deployment"></span>[configuring and deploying Windows agents](ch15-windows/windows-zabbix-agent2-config-tips.md){ .index-target }
- <span id="index-zabbix-api"></span>**Zabbix API**
    - [understanding requests and authentication](ch12-zabbix-api/API basics.md){ .index-target }
    - [automating Zabbix workflows](ch12-zabbix-api/self-engaging.md){ .index-target }
    - <span id="index-zabbix-api-compatibility"></span>[checking compatibility and breaking changes](ch12-zabbix-api/API basics.md#compatibility){ .index-target }
    - <span id="index-zabbix-api-error-handling"></span>[handling errors](ch12-zabbix-api/API basics.md#error-handling){ .index-target }
    - [troubleshooting API requests](ch12-zabbix-api/API basics.md#troubleshooting-common-api-errors){ .index-target }
    - <span id="index-zabbix-api-permissions"></span>[checking API and object permissions](ch12-zabbix-api/API basics.md#api-methods-versus-object-permissions){ .index-target }
    - *See also* [API tokens](#index-api-tokens)
- <span id="index-zabbix-mcp-server"></span>**Zabbix MCP server**
    - [installing and configuring](ch09-zabbix-extending/mcp-server.md#installing-and-configuring-the-mcp-server){ .index-target }
    - <span id="index-zabbix-mcp-server-ai-clients"></span>[connecting an AI application](ch09-zabbix-extending/mcp-server.md#connecting-an-ai-application){ .index-target }
    - <span id="index-zabbix-mcp-server-connection-testing"></span>[testing the connection and listing tools](ch09-zabbix-extending/mcp-server.md#testing-the-connection-and-listing-available-tools){ .index-target }
    - <span id="index-zabbix-mcp-server-tls"></span>[securing MCP connections](ch09-zabbix-extending/mcp-server.md#securing-the-connection-with-tls){ .index-target }
    - <span id="index-zabbix-mcp-server-tool-access"></span>[restricting tools and sensitive data](ch09-zabbix-extending/mcp-server.md#controlling-access-to-tools-and-sensitive-data){ .index-target }
    - *See also* [API tokens](#index-api-tokens), [Zabbix API](#index-zabbix-api)
- <span id="index-zabbix-proxy"></span>**Zabbix proxy**
    - <span id="index-zabbix-proxy-apm-collector"></span>[receiving OTLP telemetry](ch04-zabbix-collecting-data/telemetry.md#1-proxy-configuration-receiving-otlp-data){ .index-target }
    - <span id="index-zabbix-proxy-containers"></span>[running as containers](ch03-zabbix-proxies/proxies-as-container.md){ .index-target }[](ch03-zabbix-proxies/proxies-as-container.md#conclusion){ .index-range-end }
    - <span id="index-zabbix-proxy-data-buffering"></span>[buffering data during connection loss](ch03-zabbix-proxies/chapter.md#data-buffering-and-resilience){ .index-target }
    - <span id="index-zabbix-proxy-proxy-groups"></span>[proxy groups](ch03-zabbix-proxies/proxy-groups.md){ .index-target }[](ch03-zabbix-proxies/proxy-groups.md#conclusion){ .index-range-end }
- <span id="index-zabbix-web-service"></span>**Zabbix web service**
    - [installing and configuring](ch03-zabbix-proxies/web-services.md){ .index-target }[](ch03-zabbix-proxies/web-services.md#conclusion){ .index-range-end }
    - *See also* [automated PDF reports](#index-automated-pdf-reports)

</div>
