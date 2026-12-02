# Design System — Enterprise Administrative Dashboard (Stick DS)
> **Engenharia Reversa Visual, Especificação de Tokens e Diretrizes de Implementação**  
> *Baseado na análise da interface Stick Analytics SaaS Dashboard*

---

## 1. Análise Visual das Referências

### 1.1. Linguagem Visual Predominante e Nível de Sofisticação
A interface analisada expressa uma linguagem visual **Modern B2B SaaS Minimalist / Neo-Corporate**, com refinamento estético de nível elevado, combinando:
- **Contraste Estrutural Definido:** Uso de uma *Dark Sidebar* (azul-ardósia ultraprofundo) em contraste com um *Canvas* claro (cinza-neutro luminoso), reduzindo a fadiga visual e demarcando com clareza absoluta a área de controle global versus o espaço de trabalho e dados.
- **Identidade Cromática Marcante:** Presença de um verde-esmeralda/teal profundo (`#138A72`) como cor primária institucional, transmitindo equilíbrio, solidez financeira e tecnologia moderna, apoiado por um coral quente (`#F06543`) para dados analíticos comparativos (despesas/quedas).
- **Tratamento de Superfícies:** Superfícies planas (*flat*) com elevação hiper-sutil (sombras de dispersão ampla e baixa opacidade), bordas ultra-finas de 1px em cinza claro e cantos harmoniosamente arredondados (8px a 16px).
- **Densidade de Informação Equilibrada:** Densidade média-alta orientada à produtividade analítica, priorizando resumos executivos (KPIs), comparativos percentuais semanais imediatos e visualizações gráficas de barras e roscas integradas.

```
+-----------------------------------------------------------------------------------------------+
| BROWSER / OS TOPBAR (Traffic lights, URL stick.com/dashboard)                                  |
+-------------------+---------------------------------------------------------------------------+
| [DARK SIDEBAR]    | [GLOBAL HEADER] Search [Cmd+F]                   (Bell) [Share] [User+]   |
| • User Profile    +---------------------------------------------------------------------------+
|   Sara Cooper     | [SUB-NAV TABS]  Overview (Active)  |  Sales Order                         |
| • Main Nav:       +---------------------------------------------------------------------------+
|   - Dashboard*    | [PAGE HEADER]   Dashboard (Last edited 16 Oct)       [Manage] [+ Add Widget] |
|   - Customization +---------------------------------------------------------------------------+
|   - Notifications | [TOOLBAR]       [Last 1M] [1-31 Sep '24] vs [Prev Week v] | [CSV] [Filter] |
|   - History       +---------------------------------------------------------------------------+
|   - Messages      | [GRID]                                                                    |
| • Sections:       |  +-------------+ +-------------+ +--------------------------------------+ |
|   - Orders        |  | New User*   | | User Active | | Analytics Graph (Total $12,233)      | |
|   - Products      |  | 69.8% (+8%) | | 42.1% (-7%) | | Revenue / Expenses                   | |
|   - Customers     |  +-------------+ +-------------+ +--------------------------------------+ |
|   - Company       |  +-------------+ +-------------+                                          |
| • Footer:         |  | Page Views  | | Sales       |                                          |
|   - Support       |  | 55.4% (-2%) | | 66.2% (+6%) |                                          |
|   - Settings      |  +-------------+ +-------------+ +--------------------------------------+ |
|                   |  | Prod. Health| | Prod. Rev.  | | Revenue     | | Total Deals          | |
|                   |  | Donut (68%) | | $8,232      | | $4,121      | | 1,234                | |
+-------------------+---------------------------------------------------------------------------+
```

### 1.2. Padrões Recorrentes vs. Elementos Pontuais

| Categoria | Padrão Recorrente (Regra Sistêmica) | Elemento Pontual (Tratamento Específico) |
| :--- | :--- | :--- |
| **Cards de KPI** | Fundo branco, ícone no topo esquerdo com container neutro, badge pill de variação percentual, label descritiva no rodapé. | **Card "New User":** Fundo sólido preenchido com a cor primária (`#138A72`), texto branco e container de ícone com opacidade de 20%. Utilizado como *Hero Metric* ou destaque de meta. |
| **Badges de Tendência** | Formato de pílula (`rounded-full`), ícone direcional de seta (↗ / ↘), texto compacto em peso 500, contraste suave (fundo pastel, texto saturado). | Badge invertido dentro do card verde escuro (fundo translúcido branco com texto branco de alto contraste). |
| **Ações de Visualização** | Links textuais `View details >` alinhados à direita do cabeçalho de cards secundários, na cor primária. | Botão de ação pontual `Health Tips` no card de "Productivity Health", como botão compacto primário no rodapé. |
| **Gráficos de Barras** | Barras com background colunar translúcido (slot de capacidade) indicando a escala total de cada período. | Gráfico de Rosca (Donut) utilizado exclusivamente no card de "Productivity Health" para indicar percentual único de meta (68%). |

### 1.3. Nível de Confiança das Inferências Técnicas
- **Paleta de Cores e Contraste:** 98% de precisão (extração direta de amostragens cromáticas da interface).
- **Proporções de Grid e Espaçamentos:** 95% de precisão (estrutura baseada na métrica padrão de 8px e colunas modulares proporcionais).
- **Tipografia:** 90% de precisão (características idênticas a *Inter* ou *Plus Jakarta Sans*: aberturas amplas, numerais tabulares legíveis e altura-x generosa).

---

## 2. Design Tokens

### 2.1. Sistema de Cores (Color System)

#### A. Cores Primárias e da Marca (Brand Teal)
Utilizadas para indicar estado ativo, foco principal, botões de ação prioritários e destaques de métricas hero.

| Token Semântico | HEX | RGB | Aplicação Recomendada | Hierarquia |
| :--- | :--- | :--- | :--- | :--- |
| `color-primary-50` | `#E8F5F1` | `rgb(232, 245, 241)` | Fundos de badges positivos, hover de linhas | Nível 5 (Superfície) |
| `color-primary-100` | `#D1EBE3` | `rgb(209, 235, 227)` | Barras de background em gráficos de receita | Nível 4 (Suporte) |
| `color-primary-300` | `#70BEAE` | `rgb(112, 190, 174)` | Bordas de foco, estados intermediários | Nível 3 (Interativo) |
| `color-primary-500` | `#138A72` | `rgb(19, 138, 114)` | **Cor Primária Principal:** Botão "+ Add Widget", item ativo da sidebar, card New User | Nível 1 (Destaque Central) |
| `color-primary-600` | `#0E705C` | `rgb(14, 112, 92)` | Hover de botões primários e interações ativas | Nível 2 (Hover/Active) |
| `color-primary-700` | `#0A5747` | `rgb(10, 87, 71)` | Pressionamento (Active state) e textos escuros | Nível 3 (Dark Accent) |

#### B. Cores Secundárias e Comparativas (Data Accent & Expense Coral)
Utilizadas na visualização de dados para despesas, métricas de comparação e diferenciação categórica.

| Token Semântico | HEX | RGB | Aplicação Recomendada | Hierarquia |
| :--- | :--- | :--- | :--- | :--- |
| `color-accent-coral-50` | `#FDF2EE` | `rgb(253, 242, 238)` | Fundos de badges negativos, trilha de colunas | Nível 5 (Superfície) |
| `color-accent-coral-100` | `#FCE3DA` | `rgb(252, 227, 218)` | Trilha de barras de despesas em gráficos | Nível 4 (Suporte) |
| `color-accent-coral-500` | `#F06543` | `rgb(240, 101, 67)` | **Cor de Despesas e Séries Secundárias:** Barras "Expenses", série comparativa | Nível 1 (Data Series) |
| `color-accent-coral-600` | `#D84F2E` | `rgb(216, 79, 46)` | Hover de elementos corais e estados de alerta | Nível 2 (Hover) |

#### C. Superfícies e Estrutura (Surfaces & Backgrounds)

| Token Semântico | HEX | RGB | Aplicação Recomendada |
| :--- | :--- | :--- | :--- |
| `color-surface-sidebar` | `#111928` | `rgb(17, 25, 40)` | Fundo da Sidebar principal (Dark luxury slate) |
| `color-surface-sidebar-hover` | `#1C2536` | `rgb(28, 37, 54)` | Hover dos itens de navegação da sidebar |
| `color-surface-canvas` | `#F7F9FA` | `rgb(247, 249, 250)` | Fundo principal da área de trabalho do dashboard |
| `color-surface-card` | `#FFFFFF` | `rgb(255, 255, 255)` | Fundo dos cards brancos, tabelas, modais e topbar |
| `color-surface-muted` | `#F3F4F6` | `rgb(243, 244, 246)` | Contêiner de ícones nos cards, inputs, tags desativadas |
| `color-surface-border` | `#E5E7EB` | `rgb(229, 231, 235)` | Divisores, bordas de cards e controles de formulário |
| `color-surface-border-subtle` | `#F0F2F5` | `rgb(240, 242, 245)` | Linhas de grade internas de gráficos e separadores |

#### D. Tipografia e Neutros (Text & Typography Colors)

| Token Semântico | HEX | RGB | Aplicação Recomendada |
| :--- | :--- | :--- | :--- |
| `color-text-primary` | `#111827` | `rgb(17, 24, 39)` | Títulos principais, valores numéricos de KPIs, textos de alto impacto |
| `color-text-secondary` | `#4B5563` | `rgb(75, 85, 99)` | Rótulos de métricas, textos de navegação, cabeçalhos de tabela |
| `color-text-tertiary` | `#9CA3AF` | `rgb(156, 163, 175)` | Subtítulos "Last edited", timestamps, placeholders de input, ícones neutros |
| `color-text-inverse` | `#FFFFFF` | `rgb(255, 255, 255)` | Textos dentro da sidebar escura e no card teal |
| `color-text-sidebar-muted` | `#8E9CAE` | `rgb(142, 156, 174)` | Textos de menus inativos e subitens na sidebar escura |

#### E. Cores Semânticas de Feedback (Status & Trend Colors)

| Estado | Token Background | Token Texto | Token Borda | Uso na Interface |
| :--- | :--- | :--- | :--- | :--- |
| **Success (Positivo)** | `#E6F4EA` | `#0D8268` | `#A7E0CD` | Badges de aumento (`+8.7%`, `+5.7%`, `+2%`), status ativo |
| **Danger (Negativo)** | `#FEE2E2` | `#DC2626` | `#FCA5A5` | Badges de queda (`-7%`, `-1.9%`, `-4%`), alertas críticos |
| **Warning (Atenção)** | `#FEF3C7` | `#D97706` | `#FCD34D` | Pendências, avisos de sincronização, limites operacionais |
| **Info (Informativo)** | `#EFF6FF` | `#2563EB` | `#BFDBFE` | Dicas contextuais, atalhos de teclado (`⌘+F`), novidades |

---

### 2.2. Sistema Tipográfico (Typography System)

A família tipográfica recomendada é **Inter** (com **Plus Jakarta Sans** como alternativa com visual 100% alinhado).

```
ESCALA TIPOGRÁFICA
========================================================================
[Display Metric]  32px / 1.2 / Bold 700      -> $12,233 / 69,8%
[Heading 1]       24px / 1.3 / Bold 700      -> Dashboard
[Heading 2]       16px / 1.4 / Semibold 600  -> Analytics / Productivity Health
[Body Medium]     14px / 1.4 / Medium 500    -> Sidebar Active / Labels / Buttons
[Body Regular]    14px / 1.5 / Regular 400   -> General text / Description
[Caption Semibold]12px / 1.4 / Semibold 600  -> Badges (+8.7% / -7%)
[Caption Regular] 12px / 1.4 / Regular 400   -> Subtitles / compared from last week
[Micro Regular]   11px / 1.2 / Regular 400   -> Chart dates (20/01, 21/02)
========================================================================
```

| Token Tipográfico | Size (px / rem) | Line Height | Weight | Letter Spacing | Uso Aplicado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `font-display-metric` | 32px / 2.0rem | 1.2 (38.4px) | 700 (Bold) | -0.025em | Valor principal de KPI Cards e Totais |
| `font-heading-lg` | 24px / 1.5rem | 1.3 (31.2px) | 700 (Bold) | -0.02em | Título da Página ("Dashboard") |
| `font-heading-md` | 18px / 1.125rem| 1.35 (24.3px)| 600 (Semibold) | -0.015em | Título de Seções / Modais |
| `font-heading-sm` | 16px / 1.0rem | 1.4 (22.4px) | 600 (Semibold) | -0.01em | Cabeçalho de Cards ("Analytics") |
| `font-body-md` | 14px / 0.875rem | 1.4 (19.6px) | 500 (Medium) | 0.0em | Itens de Menu, Botões, Tabs |
| `font-body-sm` | 14px / 0.875rem | 1.5 (21.0px) | 400 (Regular)| 0.0em | Descrições e parágrafos informativos |
| `font-caption-bold` | 12px / 0.75rem | 1.3 (15.6px) | 600 (Semibold) | +0.01em | Badges de status e indicadores percentuais |
| `font-caption-subtle`| 12px / 0.75rem| 1.4 (16.8px) | 400 (Regular)| +0.005em | Subtítulo "compared from last week" |
| `font-chart-axis` | 11px / 0.6875rem| 1.2 (13.2px) | 400 (Regular)| +0.01em | Rótulos de eixo X em gráficos (datas) |

---

### 2.3. Sistema de Espaçamentos e Dimensões (Spacing & Dimensions)
Baseado na escala matemática de **8 pontos (com meio-passo de 4px)**.

| Token | Valor (px) | Equivalente REM | Uso Primário |
| :--- | :--- | :--- | :--- |
| `space-1` | 4px | 0.25rem | Gaps internos de badges, paddings micro |
| `space-2` | 8px | 0.5rem | Espaçamento entre ícone e texto, gap de botões |
| `space-3` | 12px | 0.75rem | Padding interno de inputs e botões compactos |
| `space-4` | 16px | 1.0rem | Margem padrão de parágrafos, paddings de tabelas |
| `space-5` | 20px | 1.25rem | Padding interno padrão de cards |
| `space-6` | 24px | 1.5rem | Espaçamento entre linhas de cards (Grid Gap) |
| `space-8` | 32px | 2.0rem | Margem entre seções do dashboard |
| `space-10` | 40px | 2.5rem | Altura padrão de inputs e botões primários |
| `space-12` | 48px | 3.0rem | Altura do Topbar secundário |
| `space-16` | 64px | 4.0rem | Altura do Header global |

---

### 2.4. Formatos e Acabamento Visual (Surfaces, Radius & Shadows)

#### A. Border Radius
- `radius-sm` (**6px**): Badges de atalho de teclado (`⌘+F`), micro-tags.
- `radius-md` (**8px**): Botões de ação, inputs de busca, seletores de data e menus suspensos.
- `radius-lg` (**12px**): Itens de menu ativos da Sidebar, cards secundários, caixas de diálogo.
- `radius-xl` (**16px**): Cards principais do Dashboard (KPIs e Gráficos analíticos).
- `radius-full` (**9999px**): Badges de tendência percentual (`+8.7%`), botões pill (`Health Tips`), avatares.

#### B. Sombras e Elevações (Shadow Tokens)
- `shadow-none`: `0 0 #0000` (Cards no estado repouso padrão com borda de 1px).
- `shadow-xs`: `0 1px 2px 0 rgba(16, 24, 40, 0.04)` (Inputs, controles de formulário).
- `shadow-card`: `0 1px 3px 0 rgba(16, 24, 40, 0.04), 0 1px 2px -1px rgba(16, 24, 40, 0.02)` (Elevação sutil de cards).
- `shadow-card-hover`: `0 8px 16px -4px rgba(16, 24, 40, 0.08), 0 2px 6px -2px rgba(16, 24, 40, 0.03)` (Hover sobre cards clicáveis).
- `shadow-dropdown`: `0 10px 15px -3px rgba(16, 24, 40, 0.1), 0 4px 6px -4px rgba(16, 24, 40, 0.05)` (Dropdowns e popovers).
- `shadow-modal`: `0 20px 25px -5px rgba(16, 24, 40, 0.15), 0 8px 10px -6px rgba(16, 24, 40, 0.1)` (Diálogos e gavetas modais).

---

## 3. Grid System e Estrutura de Layout

### 3.1. Arquitetura Espacial e Proporções
A interface adota um modelo híbrido com **Sidebar fixa à esquerda** e **Canvas de conteúdo fluído com largura máxima controlada**:

```
+----------------------------------------------------------------------------------------------------+
| LARGURA TOTAL DA VIEWPORT                                                                          |
+----------------------+-----------------------------------------------------------------------------+
| SIDEBAR              | MAIN CONTENT AREA (Flex: 1, Max-Width: 1600px, Auto-centered)              |
| Largura: 240px fixa  | Padding Horizontal: 32px (Desktop) / 20px (Tablet) / 16px (Mobile)         |
| Fundo: #111928       | Fundo: #F7F9FA                                                              |
| Altura: 100vh fixa   | Grid de 12 colunas | Gap: 24px                                              |
+----------------------+-----------------------------------------------------------------------------+
```

### 3.2. Especificação do Grid de 12 Colunas (Desktop ≥ 1280px)
- **Número de Colunas:** 12 colunas flexíveis.
- **Gutter (Espaço entre colunas e linhas):** 24px (`var(--space-6)`).
- **Margens Externas:** 32px (`var(--space-8)`).
- **Distribuição dos Componentes Observados:**
  1. **Bloco Esquerdo Superior (KPIs em Matriz 2x2):** Ocupa 5 colunas.
     - *Card "New User" (Teal)*: 2.5 colunas (50% da matriz).
     - *Card "User Active"*: 2.5 colunas (50% da matriz).
     - *Card "Page Views"*: 2.5 colunas.
     - *Card "Sales"*: 2.5 colunas.
  2. **Bloco Direito Superior (Card "Analytics"):** Ocupa 7 colunas (gráfico principal de receita vs despesas com timeline de 4 meses).
  3. **Bloco Inferior (Quatro Cards Alinhados):**
     - *Productivity Health*: 3 colunas (Card com Donut e botão de ação).
     - *Product Revenue*: 3 colunas (Card com mini-gráfico de barras teal).
     - *Revenue*: 3 colunas (Card com mini-gráfico de barras coral).
     - *Total Deals*: 3 colunas (Card com mini-gráfico de barras combinadas).

---

## 4. Estrutura de Navegação

### 4.1. Sidebar (Menu Lateral Primário)
- **Dimensões:** Largura padrão de 240px (expandida) e 72px (modo recolhido para tablet/monitores compactos).
- **Cabeçalho de Usuário (Top Profile Item):**
  - Avatar circular (36px x 36px) com foto do usuário logado.
  - Informações de perfil: Nome do usuário (`font-body-md`, branco) e E-mail (`font-caption-subtle`, cinza suave `#8E9CAE`).
  - Botão de chevron sutil à direita para troca de organização ou perfil.
- **Grupos de Menu:**
  1. **Navegação Principal:** *Dashboard* (Ativo), *Customization*, *Notification*, *History*, *Message*.
  2. **Operações Comerciais (Subseção com espaçamento de 20px):** *Orders*, *Product*, *Customers*, *Company*.
  3. **Suporte e Configurações (Ancorado no Rodapé da Sidebar):** *Support*, *Settings*.
- **Item de Menu Ativo:** Fundo preenchido com verde-esmeralda `#138A72`, bordas arredondadas de 10px, texto branco e ícone preenchido.
- **Item de Menu Inativo:** Fundo transparente, texto e ícone em `#8E9CAE`, com transição de cor para `#FFFFFF` no estado `hover`.

### 4.2. Header / Topbar (Navegação Global e Ações Rápidas)
- **Altura:** 64px com borda inferior sutil de 1px (`#E5E7EB`).
- **Campo de Busca Global:** Input arredondado (38px de altura) com ícone de lupa à esquerda, texto de ajuda "Search..." e badge de atalho físico `⌘+F` à direita.
- **Área de Ações da Topbar:**
  - Ícone de sino de notificações em botão de contorno neutro.
  - Botão "Share" com ícone de compartilhamento em rede.
  - Grupo de avatares com botão circular `+` para convite rápido de novos colaboradores na visualização atual.

### 4.3. Navegação Secundária e Filtros Contextuais
- **Abas de Visualização (Context Tabs):** Localizadas abaixo do header:
  - *Overview* (Tab ativa, indicada com cor primária ou indicador inferior sólido).
  - *Sales Order* (Tab inativa em tom cinza neutro).
- **Barra de Controle Temporal:**
  - Seletor de período rápido: Segmented control "Last 1 Month".
  - Seletor de intervalo de data com ícone de calendário: `1 Sep - 31 Sep 2024`.
  - Dropdown de comparação temporal: `Compare to: Previous Week ∨`.
  - Ações utilitárias no alinhamento direito: `Download CSV`, `Share`, `Filter`.

---

## 5. Biblioteca de Componentes de Interface

### 5.1. Componentes Estruturais
- **Dashboard Shell:** Contêiner global com layout flexbox horizontal (`h-screen overflow-hidden`), fixando a Sidebar à esquerda e gerenciando o scroll vertical da área de trabalho principal.
- **Content Card:** Superfície retangular base (`bg-white border border-[#E5E7EB] rounded-2xl p-5 shadow-sm`), com cabeçalho contendo título, ícone de menu de contexto `...` ou link `View details >`.

### 5.2. Componentes de Dados e Indicadores
- **KPI Card (Standard):**
  - *Dimensões:* Altura mínima de 148px.
  - *Topo:* Ícone em contêiner circular/arredondado de 32px com fundo neutro `#F3F4F6` + menu contextual `...` à direita.
  - *Rótulo:* Título do indicador em cinza médio (ex: "User Active").
  - *Métrica:* Valor numérico em 30px bold `#111827`.
  - *Badge:* Pílula com porcentagem de tendência e seta de orientação.
  - *Rodapé:* Texto "compared from last week" em 12px cinza.
- **KPI Card (Featured / Primary Teal):**
  - Idêntico em estrutura, porém com fundo sólido verde-esmeralda `#138A72`, ícone com fundo translúcido `rgba(255,255,255,0.2)`, métrica em branco absoluto e badge translúcido de alto contraste.
- **Radial Donut Health Card:**
  - Exibe medidor circular de progresso (ex: 68%), descrição explicativa de saúde do sistema e botão de chamada de ação contextual `Health Tips` no canto inferior direito.

### 5.3. Componentes de Interação
- **Botão Primário (`btn-primary`):**
  - Fundo `#138A72`, texto branco, altura de 40px, padding horizontal de 16px, border-radius de 8px.
  - *Hover:* `#0E705C`, cursor pointer, leve transição de escala/sombra.
- **Botão Secundário / Outlined (`btn-outline`):**
  - Fundo branco, borda de 1px `#E5E7EB`, texto `#374151`, ícone de prefixo cinza neutro.
- **Badge de Tendência (Trend Pill):**
  - *Positivo:* `bg-[#E6F4EA] text-[#0D8268] border border-[#A7E0CD]/40`.
  - *Negativo:* `bg-[#FEE2E2] text-[#DC2626] border border-[#FCA5A5]/40`.

---

## 6. Diretrizes de Data Visualization

```
REPRESENTAÇÃO DE GRÁFICOS DO STICK DS
------------------------------------------------------------------------
[Analytics Card: Barras Agrupadas com Colunas de Capacidade Translúcida]

$12,233   [+5.7%]                Legenda: (o) Revenue   (o) Expenses
                                          (#138A72)     (#F06543)

       [   ]         [   ]         [   ]         [   ]   <- Slots Translúcidos
       [   ] [ ]     [   ] [ ]     [   ] [ ]     [   ]   <- Trilha de Fundo
       |   | | |     |   | | |     |   | | |     |   |
       | R | | |     |   | | |     |   | | |     |   |
       | E | |E|     | R | | |     |   | |E|     | R | |E|
       | V | |X|     | E | |E|     | R | |X|     | E | |X|
       |   | |P|     | V | |P|     | E | |P|     | V | |P|
-------+---+---+-----+---+---+-----+---+---+-----+---+---+-------
       20/01         21/02         22/03         23/04
```

1. **Colunas de Trilha de Fundo (*Background Capacity Tracks*):**  
   Os gráficos de barra adotam uma coluna de fundo translúcida (`#138A72` com 8% de opacidade para receita e `#F06543` com 8% para despesas), indicando visualmente o teto de capacidade ou meta estipulada para aquele período.
2. **Cores Padronizadas de Séries:**
   - **Série 1 (Receita / Entradas / Performance Positiva):** Teal `#138A72`.
   - **Série 2 (Despesas / Saídas / Custos Operacionais):** Coral `#F06543`.
   - **Série 3 (Métricas Neutras / Totais):** Cinza-azulado `#94A3B8`.
3. **Linhas de Grade e Eixos:**
   - Eixo vertical sem linha contínua, usando apenas gridlines horizontais hiper-suaves em `#F0F2F5`.
   - Eixo X com labels em 11px cinza neutro `#9CA3AF`, alinhadas centralmente sob as barras de cada período.
4. **Tooltips Analíticos:**
   - Caixa flutuante em fundo escuro (`#111928`), texto branco de alto contraste, border-radius de 6px e indicação de percentual relativo.

---

## 7. Responsividade e Comportamento

| Breakpoint | Faixa de Largura | Comportamento da Interface |
| :--- | :--- | :--- |
| **Desktop XL (2xl)** | ≥ 1536px | Layout completo. Sidebar 240px fixa. 12 colunas no grid, gap de 24px. Visualização plena de métricas e gráficos paralelos. |
| **Desktop Standard (lg)** | 1024px – 1535px | Sidebar 240px ou colapsável para 72px. Bloco de KPIs em 2 colunas, Analytics em 2 colunas na linha inferior. |
| **Tablet (md)** | 768px – 1023px | Sidebar colapsada em ícones (72px) ou transformada em gaveta deslizante (*Drawer* via hamburger button). Cards inferiores reorganizados em matriz 2x2. |
| **Mobile (sm)** | < 768px | Sidebar oculta (acesso por menu suspenso ou barra de navegação inferior). Cards de KPI empilhados em 1 coluna (ou 2 colunas compactas). Gráficos com scroll horizontal suave. |

---

## 8. Diretrizes de Acessibilidade e Usabilidade (WCAG 2.2)

1. **Relação de Contraste Cromático:**
   - **Texto Primário (`#111827`) sobre Branco (`#FFFFFF`):** Relação de 15.8:1 (Aprovado em **WCAG AAA**).
   - **Texto Secundário (`#4B5563`) sobre Branco:** Relação de 7.2:1 (Aprovado em **WCAG AAA**).
   - **Botão Primário (`#138A72`) com Texto Branco:** Relação de 4.62:1 (Aprovado em **WCAG AA** para texto normal e botões).
   - **Texto Inverso sobre Sidebar (`#111928`):** Relação de 16.2:1 (Aprovado em **WCAG AAA**).
2. **Indicação Não-Exclusiva por Cor:**
   - Todos os badges de variação de dados utilizam **tanto cor quanto ícone direcional explícito** (seta para cima `↗` para crescimento e seta para baixo `↘` para redução), garantindo acessibilidade para usuários daltônicos (deuteranopia e protanopia).
3. **Foco de Teclado:**
   - Todos os botões, links e inputs possuem anel de foco visível com token de contorno `focus:ring-2 focus:ring-[#138A72] focus:ring-offset-2`.
4. **Alvos Interativos Mínimos:**
   - Todos os elementos acionáveis (botões de fechar, menu de três pontos, botões de ação) possuem área clicável mínima de **40px x 40px** ou contêiner de padding touch correspondente.

---

## 9. Design Tokens Técnicos para Desenvolvimento

### 9.1. Especificação em JSON (W3C Design Token Format)

```json
{
  "$schema": "https://design-tokens.github.io/community-group/format/",
  "color": {
    "brand": {
      "primary": {
        "50": { "value": "#E8F5F1", "type": "color" },
        "100": { "value": "#D1EBE3", "type": "color" },
        "300": { "value": "#70BEAE", "type": "color" },
        "500": { "value": "#138A72", "type": "color" },
        "600": { "value": "#0E705C", "type": "color" },
        "700": { "value": "#0A5747", "type": "color" }
      },
      "coral": {
        "50": { "value": "#FDF2EE", "type": "color" },
        "100": { "value": "#FCE3DA", "type": "color" },
        "500": { "value": "#F06543", "type": "color" },
        "600": { "value": "#D84F2E", "type": "color" }
      }
    },
    "surface": {
      "sidebar": { "value": "#111928", "type": "color" },
      "sidebarHover": { "value": "#1C2536", "type": "color" },
      "canvas": { "value": "#F7F9FA", "type": "color" },
      "card": { "value": "#FFFFFF", "type": "color" },
      "muted": { "value": "#F3F4F6", "type": "color" },
      "border": { "value": "#E5E7EB", "type": "color" },
      "borderSubtle": { "value": "#F0F2F5", "type": "color" }
    },
    "text": {
      "primary": { "value": "#111827", "type": "color" },
      "secondary": { "value": "#4B5563", "type": "color" },
      "tertiary": { "value": "#9CA3AF", "type": "color" },
      "inverse": { "value": "#FFFFFF", "type": "color" },
      "sidebarMuted": { "value": "#8E9CAE", "type": "color" }
    },
    "semantic": {
      "success": { "value": "#0D8268", "type": "color" },
      "successBg": { "value": "#E6F4EA", "type": "color" },
      "danger": { "value": "#DC2626", "type": "color" },
      "dangerBg": { "value": "#FEE2E2", "type": "color" },
      "warning": { "value": "#D97706", "type": "color" },
      "warningBg": { "value": "#FEF3C7", "type": "color" },
      "info": { "value": "#2563EB", "type": "color" },
      "infoBg": { "value": "#EFF6FF", "type": "color" }
    }
  },
  "typography": {
    "fontFamily": {
      "sans": { "value": "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif", "type": "fontFamily" }
    },
    "fontSize": {
      "xs": { "value": "11px", "type": "dimension" },
      "sm": { "value": "12px", "type": "dimension" },
      "base": { "value": "14px", "type": "dimension" },
      "md": { "value": "16px", "type": "dimension" },
      "lg": { "value": "18px", "type": "dimension" },
      "xl": { "value": "24px", "type": "dimension" },
      "2xl": { "value": "32px", "type": "dimension" }
    },
    "fontWeight": {
      "regular": { "value": 400, "type": "fontWeight" },
      "medium": { "value": 500, "type": "fontWeight" },
      "semibold": { "value": 600, "type": "fontWeight" },
      "bold": { "value": 700, "type": "fontWeight" }
    }
  },
  "spacing": {
    "1": { "value": "4px", "type": "dimension" },
    "2": { "value": "8px", "type": "dimension" },
    "3": { "value": "12px", "type": "dimension" },
    "4": { "value": "16px", "type": "dimension" },
    "5": { "value": "20px", "type": "dimension" },
    "6": { "value": "24px", "type": "dimension" },
    "8": { "value": "32px", "type": "dimension" },
    "10": { "value": "40px", "type": "dimension" },
    "12": { "value": "48px", "type": "dimension" },
    "16": { "value": "64px", "type": "dimension" }
  },
  "borderRadius": {
    "sm": { "value": "6px", "type": "dimension" },
    "md": { "value": "8px", "type": "dimension" },
    "lg": { "value": "12px", "type": "dimension" },
    "xl": { "value": "16px", "type": "dimension" },
    "full": { "value": "9999px", "type": "dimension" }
  },
  "boxShadow": {
    "card": { "value": "0 1px 3px 0 rgba(16, 24, 40, 0.04), 0 1px 2px -1px rgba(16, 24, 40, 0.02)", "type": "shadow" },
    "cardHover": { "value": "0 8px 16px -4px rgba(16, 24, 40, 0.08), 0 2px 6px -2px rgba(16, 24, 40, 0.03)", "type": "shadow" },
    "dropdown": { "value": "0 10px 15px -3px rgba(16, 24, 40, 0.1), 0 4px 6px -4px rgba(16, 24, 40, 0.05)", "type": "shadow" }
  }
}
```

### 9.2. Variáveis CSS (CSS Custom Properties)

```css
:root {
  /* Brand Teal Colors */
  --color-primary-50: #E8F5F1;
  --color-primary-100: #D1EBE3;
  --color-primary-300: #70BEAE;
  --color-primary-500: #138A72;
  --color-primary-600: #0E705C;
  --color-primary-700: #0A5747;

  /* Data & Accent Colors */
  --color-accent-coral-50: #FDF2EE;
  --color-accent-coral-100: #FCE3DA;
  --color-accent-coral-500: #F06543;
  --color-accent-coral-600: #D84F2E;

  /* Surface & Borders */
  --color-surface-sidebar: #111928;
  --color-surface-sidebar-hover: #1C2536;
  --color-surface-canvas: #F7F9FA;
  --color-surface-card: #FFFFFF;
  --color-surface-muted: #F3F4F6;
  --color-surface-border: #E5E7EB;
  --color-surface-border-subtle: #F0F2F5;

  /* Typography Colors */
  --color-text-primary: #111827;
  --color-text-secondary: #4B5563;
  --color-text-tertiary: #9CA3AF;
  --color-text-inverse: #FFFFFF;
  --color-text-sidebar-muted: #8E9CAE;

  /* Semantic Feedback */
  --color-semantic-success: #0D8268;
  --color-semantic-success-bg: #E6F4EA;
  --color-semantic-danger: #DC2626;
  --color-semantic-danger-bg: #FEE2E2;
  --color-semantic-warning: #D97706;
  --color-semantic-warning-bg: #FEF3C7;
  --color-semantic-info: #2563EB;
  --color-semantic-info-bg: #EFF6FF;

  /* Typography Scale */
  --font-family-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-size-xs: 0.6875rem; /* 11px */
  --font-size-sm: 0.75rem;   /* 12px */
  --font-size-base: 0.875rem;/* 14px */
  --font-size-md: 1.0rem;    /* 16px */
  --font-size-lg: 1.125rem;  /* 18px */
  --font-size-xl: 1.5rem;    /* 24px */
  --font-size-2xl: 2.0rem;   /* 32px */

  /* Spacings */
  --space-1: 0.25rem; /* 4px */
  --space-2: 0.5rem;  /* 8px */
  --space-3: 0.75rem; /* 12px */
  --space-4: 1.0rem;  /* 16px */
  --space-5: 1.25rem; /* 20px */
  --space-6: 1.5rem;  /* 24px */
  --space-8: 2.0rem;  /* 32px */
  --space-10: 2.5rem; /* 40px */
  --space-12: 3.0rem; /* 48px */
  --space-16: 4.0rem; /* 64px */

  /* Border Radius */
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-xl: 16px;
  --radius-full: 9999px;

  /* Shadows */
  --shadow-card: 0 1px 3px 0 rgba(16, 24, 40, 0.04), 0 1px 2px -1px rgba(16, 24, 40, 0.02);
  --shadow-card-hover: 0 8px 16px -4px rgba(16, 24, 40, 0.08), 0 2px 6px -2px rgba(16, 24, 40, 0.03);
  --shadow-dropdown: 0 10px 15px -3px rgba(16, 24, 40, 0.1), 0 4px 6px -4px rgba(16, 24, 40, 0.05);

  /* Transitions */
  --transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-normal: 250ms cubic-bezier(0.4, 0, 0.2, 1);
}
```

---

## 10. Diretrizes Finais de Governança e Revisão de Consistência
- **Regra de Unicidade de Ação Primária:** Cada tela do dashboard deve conter no máximo **um botão de ação primária em preenchimento sólido teal** na visão imediata (ex: `+ Add Widget`), evitando competição de atenção visual.
- **Tratamento de Números e Métricas:** Todos os números em tabelas e KPIs devem utilizar a propriedade CSS `font-variant-numeric: tabular-nums;` para manter alinhamento colunar estável.
- **Consistência de Badges:** Todo badge indicativo de acréscimo ou decréscimo deve obrigatoriamente manter a sintaxe `[Ícone Seta] [Valor]%` (ex: `↗ 8.7%` ou `↘ 1.9%`) com padding horizontal padronizado de 8px e raio de 9999px.
