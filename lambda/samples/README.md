# Exemplos de Funções Lambda

Exemplos de funções Lambda em Python para demonstrações do curso.

---

## 1. Hello World

**Arquivo**: `lambda_basic_hello.py`
**Nome sugerido para a função**: `demo-lambda-basic-hello`

Lambda simples que retorna uma mensagem de olá mundo. Demonstra a estrutura básica de uma função Lambda em Python.

### Criar no Console:

**Console AWS → Lambda → Create function**

- **Function name**: `demo-lambda-basic-hello`
- **Runtime**: Python 3.12
- **Execution role**: Use existing role → `demo-lambda-role`

Após criar, cole o código do arquivo na aba **Code** e clique em **Deploy**.

---

## 2. Erros Aleatórios

**Arquivo**: `lambda_error_random.py`
**Nome sugerido para a função**: `demo-lambda-error-random`

Lambda que gera erros aleatórios por timeout. Sorteia um tempo de sleep entre 0 e 10 segundos. Com timeout padrão de 3 segundos, a maioria das execuções falhará. Útil para demonstrar comportamento de erros e monitoramento.

### Criar no Console:

**Console AWS → Lambda → Create function**

- **Function name**: `demo-lambda-error-random`
- **Runtime**: Python 3.12
- **Execution role**: Use existing role → `demo-lambda-role`

Após criar, cole o código do arquivo na aba **Code** e clique em **Deploy**.

### Filtro Customizado para Monitoramento de Erros

Após executar a função algumas vezes para gerar logs, você pode criar um metric filter no CloudWatch para capturar os erros de aplicação registrados pela função.

#### Gerar Dados de Log

Execute a função várias vezes (pelo botão **Test** no console) para garantir que existam logs com mensagens de erro registradas.

#### Criar Metric Filter

Acesse o [Console do CloudWatch Logs](https://console.aws.amazon.com/cloudwatch/home#logs:) e selecione o Log Group `/aws/lambda/demo-lambda-error-random`.

Clique em **Actions > Create metric filter** e use o seguinte padrão:

```
"ERRO"
```

> **Nota:** Este filtro busca a string literal `ERRO` nos logs. Como a função usa `logger.error("ERRO: Este sleep causara timeout!")`, todas as execuções que detectam que o sleep vai causar timeout serão capturadas.

Use o recurso **Test pattern** para validar que o filtro encontra correspondências nos logs existentes. Em seguida, defina a métrica:

- **Filter name**: `ErrorFilter`
- **Metric namespace**: `Custom/Lambda`
- **Metric name**: `ApplicationError`
- **Metric value**: `1`

Finalize o assistente para criar o filtro. A partir desse momento, cada log contendo `ERRO` incrementará a métrica customizada, que pode ser usada para criar alarmes no CloudWatch ou visualizar em dashboards.

#### Alternativa: Filtro com JSON e Regex para Status Codes

Se a sua Lambda logar objetos JSON estruturados (ex: `{"statusCode": 401, "body": {...}}`), você pode criar filtros mais sofisticados usando regex. Por exemplo, para capturar qualquer erro 4xx:

```
{ $.statusCode = %4[0-9]{2}% }
```

Esse padrão usa regex para casar com qualquer `statusCode` entre 400 e 499: `4` é o dígito literal, e `[0-9]{2}` significa exatamente 2 dígitos de 0 a 9 — ou seja, 400 a 499. Para isso, basta que sua função registre os logs em formato JSON estruturado com o campo `statusCode`.

> Se ficou alguma dúvida sobre como configurar alertas de erros com SNS, recomendo conferir este blogpost onde mostro o processo completo com imagens de cada passo: https://blog.devops.dev/building-a-lambda-based-monitoring-stack-with-cloudwatch-and-sns-alerts-96d094751030

---

## 3. Observabilidade com OpenTelemetry e X-Ray

**Arquivo**: `lambda_otel_segments.py`
**Nome sugerido para a função**: `demo-lambda-otel-segments`

Lambda instrumentada com OpenTelemetry que simula acesso a banco de dados e chamada de API externa, gerando subsegmentos visíveis no X-Ray. Cada operação tem latência simulada por sorteio aleatório (150–300ms para banco, 500–1000ms para API).

### Layer necessário:

Este código depende do layer `AWSOpenTelemetryDistroPython`, fornecido nativamente pela AWS. Na data de desenvolvimento deste exemplo (março de 2026), o layer está disponível no ARN:

```
arn:aws:lambda:us-east-1:615299751070:layer:AWSOpenTelemetryDistroPython:24
```

Este layer é compatível com Python 3.10, 3.11, 3.12 e 3.13. Por isso, vamos criar esta Lambda na versão **Python 3.13**. Eventualmente novas versões do layer devem suportar versões mais recentes do Python.

Caso tenha criado a Lambda com uma versão diferente do Python, é possível alterar depois: na aba **Code** do console da Lambda, em **Runtime settings**, clique em **Edit** e ajuste a versão.

Em caso de dúvidas, consulte a documentação atual: https://aws-otel.github.io/docs/getting-started/lambda

### Criar no Console:

**Console AWS → Lambda → Create function**

- **Function name**: `demo-lambda-otel-segments`
- **Runtime**: Python 3.13
- **Execution role**: Use existing role → `demo-lambda-role`

Após criar, cole o código do arquivo na aba **Code** e clique em **Deploy**.

### Permissões adicionais:

Esta Lambda requer permissões extras para enviar dados ao X-Ray. Ao ativar o tracing pelo console da AWS (aba **Configuration** → **Monitoring and operations tools** → habilitar **Active tracing** e **CloudWatch Application Signals**), as permissões e o layer são adicionados automaticamente. Por isso, na aula vamos criar pelo console e depois conferir o resultado.

Para mais detalhes sobre observabilidade com OpenTelemetry e X-Ray, consulte o blogpost:
https://aws.plainenglish.io/aws-lambda-observability-with-opentelemetry-and-x-ray-b101bf7c1181

### Grupos do X-Ray:

Para filtrar os traces dessa Lambda, crie grupos em **CloudWatch Console → Application Signals → Settings → X-Ray Traces → Groups**:

| Group Name                      | Filter Expression                    | Descrição                                      |
| ------------------------------- | ------------------------------------ | ---------------------------------------------- |
| environment-demo                | `annotation.environment = "demo"`    | Traces do ambiente demo                        |
| db-latency-over-200ms           | `annotation.db_latency_ms > 200`     | Consultas ao banco acima de 200ms              |
| api-latency-over-800ms          | `annotation.api_latency_ms > 800`    | Chamadas de API externa acima de 800ms         |
| total-latency-over-1000ms       | `annotation.total_latency_ms > 1000` | Execuções com latência total acima de 1 segundo |
