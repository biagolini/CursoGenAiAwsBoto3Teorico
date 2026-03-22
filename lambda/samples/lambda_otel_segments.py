import json
import logging
import random
import time
from opentelemetry import trace

logger = logging.getLogger()
logger.setLevel(logging.INFO)

tracer = trace.get_tracer(__name__)

def lambda_handler(event, context):
    """
    Lambda que simula acesso a banco de dados e chamada de API externa,
    instrumentada com OpenTelemetry para gerar subsegmentos no X-Ray.
    """

    logger.info("Iniciando processamento da requisição")

    # ---------------------------------------------------------
    # Segmento 1: Simular consulta ao banco de dados
    # ---------------------------------------------------------
    with tracer.start_as_current_span("consulta_banco_dados") as db_span:
        db_latency_ms = random.randint(150, 300)
        db_span.set_attribute("db.system", "postgresql")
        db_span.set_attribute("db.operation", "SELECT")
        db_span.set_attribute("db.latency_ms", db_latency_ms)

        logger.info(f"Banco de dados - latência simulada: {db_latency_ms}ms")
        time.sleep(db_latency_ms / 1000)

        db_result = {"user_id": 42, "nome": "Exemplo"}
        db_span.add_event("query_concluida", {"registros_retornados": 1})

    logger.info("Consulta ao banco concluída com sucesso")

    # ---------------------------------------------------------
    # Segmento 2: Simular chamada de API externa
    # ---------------------------------------------------------
    with tracer.start_as_current_span("chamada_api_externa") as api_span:
        api_latency_ms = random.randint(500, 1000)
        api_span.set_attribute("http.method", "GET")
        api_span.set_attribute("http.url", "https://api.exemplo.com/dados")
        api_span.set_attribute("http.latency_ms", api_latency_ms)

        logger.info(f"API externa - latência simulada: {api_latency_ms}ms")
        time.sleep(api_latency_ms / 1000)

        api_result = {"status": "ok", "dados": [1, 2, 3]}
        api_span.set_attribute("http.status_code", 200)
        api_span.add_event("resposta_recebida", {"status": "ok"})

    logger.info("Chamada à API externa concluída com sucesso")

    # ---------------------------------------------------------
    # Enriquecer span principal com anotações
    # ---------------------------------------------------------
    span = trace.get_current_span()
    total_latency_ms = db_latency_ms + api_latency_ms

    span.set_attribute("environment", "demo")
    span.set_attribute("total_latency_ms", total_latency_ms)
    span.set_attribute("db_latency_ms", db_latency_ms)
    span.set_attribute("api_latency_ms", api_latency_ms)

    span.set_attribute(
        "aws.xray.annotations",
        ["environment", "total_latency_ms", "db_latency_ms", "api_latency_ms"],
    )

    logger.info(f"Latência total: {total_latency_ms}ms (DB: {db_latency_ms}ms + API: {api_latency_ms}ms)")

    return {
        "statusCode": 200,
        "body": {
            "message": "Processamento concluído",
            "db_result": db_result,
            "api_result": api_result,
            "latency": {
                "db_ms": db_latency_ms,
                "api_ms": api_latency_ms,
                "total_ms": total_latency_ms,
            },
        },
    }
