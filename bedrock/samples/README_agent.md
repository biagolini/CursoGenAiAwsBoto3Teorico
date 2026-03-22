# Configuração Prévia no AWS Console

Antes de executar o notebook, crie um agente simples no Bedrock:

## 1. Criar Agente Bedrock

**Console AWS → Amazon Bedrock → Agents → Create Agent**

### Configurações Básicas:
- **Agent name**: `agente-curso-simples`
- **Agent description**: `Agente simples para demonstração de sessões`
- **User input**: Enable
- **Agent instructions**: 
  ```
  Você é um assistente educacional que responde perguntas sobre geografia e história.
  Seja conciso e direto nas respostas.
  ```

### Modelo:
- **Model**: `Anthropic Claude 3 Haiku` (mais barato para testes)

### Action Groups:
- Não adicione nenhum action group (deixe vazio)

### Knowledge Bases:
- Não adicione knowledge base (deixe vazio)

Clique em **Create Agent** e aguarde a criação.

---

## 2. Preparar o Agente

Após criar o agente:

1. Clique em **Prepare** (botão laranja no topo)
2. Aguarde o status mudar para **Prepared**

---

## 3. Obter o Agent ID

Na página do agente, copie o **Agent ID** (formato: `XXXXXXXXXX`)

Você usará esse ID no notebook na constante `AGENT_ID`.

---

## Estrutura do Agente

```
agente-curso-simples
├── Model: Claude 3 Haiku
├── Instructions: Assistente educacional
├── Action Groups: Nenhum
└── Knowledge Bases: Nenhuma
```

**Nota**: Este é um agente básico sem ferramentas. O foco é demonstrar o gerenciamento de sessões.
