# Exemplos de Parâmetros para AWS Systems Manager Parameter Store

Este diretório contém exemplos de parâmetros que serão criados no SSM Parameter Store para demonstração.

## Criar Parâmetros

1. Acesse **AWS Systems Manager** no console
2. No menu lateral, clique em **Parameter Store**
3. Clique em **Create parameter**

### Parâmetro 1: database_host

1. **Name**: `/projetox/dev/database_host`
2. **Description**: `Host do banco de dados de desenvolvimento`
3. **Tier**: Standard
4. **Type**: String
5. **Data type**: text
6. **Value**: `database.dev.example.com`
7. Clique em **Create parameter**

### Parâmetro 2: database_port

1. **Name**: `/projetox/dev/database_port`
2. **Description**: `Porta do banco de dados`
3. **Tier**: Standard
4. **Type**: String
5. **Data type**: text
6. **Value**: `5432`
7. Clique em **Create parameter**

### Parâmetro 3: api_timeout

1. **Name**: `/projetox/dev/api_timeout`
2. **Description**: `Timeout em segundos para chamadas de API`
3. **Tier**: Standard
4. **Type**: String
5. **Data type**: text
6. **Value**: `30`
7. Clique em **Create parameter**

### Parâmetro 4: max_retries

1. **Name**: `/projetox/dev/max_retries`
2. **Description**: `Número máximo de tentativas em caso de erro`
3. **Tier**: Standard
4. **Type**: String
5. **Data type**: text
6. **Value**: `3`
7. Clique em **Create parameter**

### Parâmetro 5: feature_flags

1. **Name**: `/projetox/dev/feature_flags`
2. **Description**: `Feature flags em formato JSON`
3. **Tier**: Standard
4. **Type**: String
5. **Data type**: text
6. **Value**: `{"enable_new_ui": true, "enable_beta_features": false}`
7. Clique em **Create parameter**

### Parâmetro 6: api_key (SecureString)

1. **Name**: `/projetox/dev/api_key`
2. **Description**: `Chave de API criptografada`
3. **Tier**: Standard
4. **Type**: SecureString
5. **KMS key source**: My current account
6. **KMS Key ID**: alias/aws/ssm (padrão)
7. **Value**: `demo-api-key-12345-encrypted`
8. Clique em **Create parameter**

## Observações

- Use `/` no início do nome para criar hierarquia
- SecureString usa KMS para criptografia
- Standard tier: até 10.000 parâmetros gratuitos
- Advanced tier: necessário para parâmetros > 4KB ou > 10.000 parâmetros
- Parâmetros podem ter tags para organização
