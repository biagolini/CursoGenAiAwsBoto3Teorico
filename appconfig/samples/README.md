# Exemplo AWS AppConfig - Chatbot WhatsApp

Este exemplo demonstra como usar AWS AppConfig para gerenciar configurações de um chatbot que atende clientes via WhatsApp e usa Amazon Bedrock para processar mensagens.

## Cenário

Um chatbot que:
- Recebe mensagens de clientes via WhatsApp
- Usa Amazon Bedrock para gerar respostas
- Permite agendamentos
- Tem horário de funcionamento configurável
- Processa mensagens de áudio (opcional)

## Passo a Passo no Console AWS

### 1. Criar Application

1. Acesse o console do **AWS AppConfig**
2. Clique em **Create** e selecione **Application**
3. Preencha:
   - **Name**: `ChatbotWhatsApp`
   - **Description**: `Configurações do chatbot de agendamentos`
4. Clique em **Create application**

### 2. Criar Environment

1. Dentro da aplicação `ChatbotWhatsApp`, vá para a aba **Environments**
2. Clique em **Create environment**
3. Preencha:
   - **Name**: `production`
   - **Description**: `Ambiente de produção`
4. Clique em **Create environment**

### 3. Criar Configuration Profile

1. Vá para a aba **Configuration profiles**
2. Clique em **Create** e selecione **Freeform configuration profile**
3. Preencha:
   - **Name**: `ChatbotConfig`
   - **Description**: `Configurações operacionais do chatbot`
4. Clique em **Next**

### 4. Adicionar Configuração

Na tela de **Configuration definition**:

1. Selecione **AWS AppConfig hosted configuration**
2. Em **Configuration data**, selecione **JSON**
3. Cole o seguinte conteúdo:

```json
{
  "business_hours_start": "08:00",
  "business_hours_end": "23:00",
  "transcribe_enabled": false,
  "audio_min_size_kb": 10,
  "audio_max_size_kb": 275,
  "error_message": "Desculpe, estou com dificuldades técnicas no momento. Um atendente humano entrará em contato em breve."
}
```

### 5. Adicionar Validator (Opcional mas Recomendado)

1. Na seção **Validators**, clique em **Add validator**
2. Selecione **JSON Schema**
3. Cole o seguinte schema:

```json
{
  "type": "object",
  "required": [
    "business_hours_start",
    "business_hours_end",
    "transcribe_enabled"
  ],
  "properties": {
    "business_hours_start": {
      "type": "string",
      "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
      "description": "Horário de início no formato HH:MM"
    },
    "business_hours_end": {
      "type": "string",
      "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
      "description": "Horário de término no formato HH:MM"
    },
    "transcribe_enabled": {
      "type": "boolean",
      "description": "Habilitar transcrição de áudio"
    },
    "audio_min_size_kb": {
      "type": "integer",
      "minimum": 1,
      "description": "Tamanho mínimo de áudio em KB"
    },
    "audio_max_size_kb": {
      "type": "integer",
      "maximum": 1024,
      "description": "Tamanho máximo de áudio em KB"
    },
    "error_message": {
      "type": "string",
      "minLength": 10,
      "description": "Mensagem de erro para o usuário"
    }
  }
}
```

4. Clique em **Create configuration profile**

### 6. Fazer Deploy

1. Na lista de **Configuration profiles**, clique em `ChatbotConfig`
2. Clique em **Start deployment**
3. Selecione:
   - **Environment**: `production`
   - **Deployment strategy**: `AppConfig.AllAtOnce` (para teste rápido)
4. Clique em **Start deployment**

## O que é cada opção no Console?

Quando você clica em **Create** no dashboard, as opções significam:

- **Feature flag configuration profile**: Para feature flags (ativar/desativar funcionalidades)
- **Freeform configuration profile**: Para configurações gerais em qualquer formato (JSON, YAML, texto)
- **Application**: Container lógico que agrupa configurações relacionadas
- **Extension**: Integrações com outros serviços AWS durante deployments
- **Deployment strategy**: Define como a configuração é implantada (gradual, imediata, etc.)

## Como funciona o Validator?

O validator JSON Schema:
- **Valida durante o `StartDeployment`** (não durante `CreateHostedConfigurationVersion`)
- Garante que campos obrigatórios existem
- Verifica tipos de dados (string, integer, boolean)
- Valida formatos (ex: horário no formato HH:MM)
- Define valores mínimos/máximos
- **Bloqueia o deployment se a validação falhar**

### Importante: Quando a validação acontece

- ✅ **Durante deployment** (`StartDeployment`): Validação automática
- ✅ **Chamada explícita** (`ValidateConfiguration`): Validação manual
- ❌ **Criação de versão** (`CreateHostedConfigurationVersion`): SEM validação

Isso significa que você pode criar versões de configuração inválidas, mas elas serão rejeitadas quando tentar fazer o deployment.

### Exemplos de erros bloqueados durante deployment:

```json
{
  "business_hours_start": "25:00"  // ❌ Hora inválida (pattern não corresponde)
}
```

```json
{
  "transcribe_enabled": "sim"  // ❌ Tipo errado (esperado: boolean)
}
```

```json
{
  "audio_max_size_kb": 2000  // ❌ Valor acima do máximo (1024)
}
```

```json
{
  "business_hours_start": "08:00",
  "business_hours_end": "23:00"
  // ❌ Campo obrigatório "transcribe_enabled" faltando
}
```

## IDs Necessários para o Notebook

Após criar os recursos, anote os IDs:

1. **Application ID**: Na página da aplicação, copie o ID (formato: `abc123`)
2. **Environment ID**: Na aba Environments, copie o ID (formato: `xyz789`)
3. **Configuration Profile ID**: Na aba Configuration profiles, copie o ID (formato: `profile-123`)

Esses IDs serão usados no notebook Python para recuperar as configurações.
