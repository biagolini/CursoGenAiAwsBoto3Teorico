# Exemplos de Secrets para AWS Secrets Manager

Este diretório contém exemplos de secrets que serão criados no AWS Secrets Manager para demonstração.

## Secrets a Criar

### 1. demo/api/openai-key
Chave de API da OpenAI.

**Tipo**: Other type of secret
**Secret value**: Key/value pairs

- **Key**: `api_key`
- **Value**: `sk-proj-1234567890abcdefghijklmnopqrstuvwxyz`

### 2. demo/api/whatsapp-token
Token de API do WhatsApp.

**Tipo**: Other type of secret
**Secret value**: Plaintext (texto simples)

```
EAABwzLixnjYBO1234567890abcdefghijklmnopqrstuvwxyz
```

## Instruções de Configuração no Console AWS

### Criar Secrets

1. Acesse **AWS Secrets Manager** no console
2. Clique em **Store a new secret**

#### Secret 1: OpenAI Key

1. **Secret type**: Other type of secret
2. **Key/value pairs**: Selecione **Key/value**
3. Adicione:
   - **Key**: `api_key`
   - **Value**: `sk-proj-1234567890abcdefghijklmnopqrstuvwxyz`
4. Clique em **Next**
5. **Secret name**: `demo/api/openai-key`
6. **Description**: `Chave de API da OpenAI`
7. Clique em **Next**
8. **Rotation**: Disable automatic rotation (para demo)
9. Clique em **Next** → **Store**

#### Secret 2: WhatsApp Token

1. **Secret type**: Other type of secret
2. **Key/value pairs**: Clique em **Plaintext**
3. Cole o token do WhatsApp
4. Clique em **Next**
5. **Secret name**: `demo/api/whatsapp-token`
6. **Description**: `Token de acesso da API do WhatsApp`
7. Clique em **Next**
8. **Rotation**: Disable automatic rotation
9. Clique em **Next** → **Store**

## Valores para Usar nos Notebooks

Após criar os secrets, use estes nomes nos notebooks:

```python
SECRET_OPENAI_KEY = 'demo/api/openai-key'
SECRET_WHATSAPP_TOKEN = 'demo/api/whatsapp-token'
```

## Observações

- Os valores acima são apenas exemplos para demonstração
- Em produção, use valores reais e seguros
- Nunca commite secrets reais no git
- Considere habilitar rotação automática para secrets de produção
