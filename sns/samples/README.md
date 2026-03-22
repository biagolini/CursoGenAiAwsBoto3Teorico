# Configuração do SNS Topic

## 1. Criar o Topic

1. Acesse o **Amazon SNS** no console AWS
2. Vá em **Topics** → **Create topic**
3. Configurações:
   - **Type**: Standard
   - **Name**: `demonstrativo-alertas-curso`
   - **Display name**: `Alertas Curso AWS`
4. Clique em **Create topic**

## 2. Cadastrar Subscriptions (E-mails)

Dentro do topic criado, clique em **Create subscription** e cadastre dois e-mails:

| E-mail               | Subscription filter policy |
|-----------------------|----------------------------|
| `email1@example.com`  | `{"grupo": ["grupoA"]}`    |
| `email2@example.com`  | Nenhum                     |

### Para o e-mail COM filtro (`email1@example.com`):

1. **Protocol**: Email
2. **Endpoint**: `email1@example.com`
3. Clique em **Create subscription**
4. Após criar, clique na subscription e vá em **Edit**
5. Em **Subscription filter policy**, selecione **Enabled** e cole:

```json
{
  "grupo": [
    "grupoA"
  ]
}
```

6. Salve

### Para o e-mail SEM filtro (`email2@example.com`):

1. **Protocol**: Email
2. **Endpoint**: `email2@example.com`
3. Clique em **Create subscription**
4. Não configure nenhum filtro

> **Importante**: Confirme ambas as subscriptions clicando no link de confirmação enviado para cada e-mail.

## 3. Atualizar o Notebook

Copie o ARN do topic criado e substitua no notebook `01_sns_demo.ipynb`:

```python
SNS_TOPIC_ARN = 'arn:aws:sns:us-east-1:123456789012:demonstrativo-alertas-curso'
```

## Comportamento Esperado

- **Exemplo 1** (mensagem simples): Ambos os e-mails recebem
- **Exemplo 2** (JSON estruturado): Ambos os e-mails recebem
- **Exemplo 3** (mensagem com atributos `grupo: grupoA`): Apenas `email1@example.com` recebe, pois `email2@example.com` não tem filtro que restrinja — na verdade, subscriptions sem filtro recebem **tudo**

> **Nota sobre filtros**: Uma subscription **sem filtro** recebe todas as mensagens. Uma subscription **com filtro** só recebe mensagens cujos atributos correspondam ao filtro. Portanto, no exemplo 3, ambos os e-mails recebem. Para que apenas `email1@example.com` recebesse, `email2@example.com` precisaria ter um filtro diferente (ex: `{"grupo": ["grupoB"]}`).
