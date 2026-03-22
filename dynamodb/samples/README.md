# Configuração Prévia no AWS Console

Antes de executar o notebook, crie a tabela DynamoDB:

## 1. Criar Tabela

**Console AWS → DynamoDB → Tables → Create table**

- **Table name**: `usuarios-curso`
- **Partition key**: `user_id` (String)
- **Sort key**: Deixe em branco
- **Table settings**: Default settings
- Clique em **Create table**

Aguarde a tabela ficar com status **Active** (leva ~1 minuto).

---

## Estrutura da Tabela

```
usuarios-curso
├── Partition Key: user_id (String)
└── Attributes: nome, email, idade, cidade (definidos dinamicamente)
```
