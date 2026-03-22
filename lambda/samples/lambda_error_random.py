import json
import logging
import random
import time

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    Lambda que gera erros aleatórios por timeout.
    Sorteia um tempo de sleep entre 0 e 10 segundos.
    Com timeout padrão de 3 segundos, ~70% das execuções falharão.
    """
    
    # Usar valor do event ou sortear (0 a 10 segundos)
    sleep_time = event.get('sleep_time', random.randint(0, 10))
    
    logger.info(f"Sorteio: {sleep_time} segundos de sleep")
    logger.info(f"Timeout configurado: 3 segundos (padrao)")
    
    if sleep_time >= 3:
        logger.error("ERRO: Este sleep causara timeout!")
    else:
        logger.info("SUCESSO: Este sleep esta dentro do limite")
    
    # Executar sleep
    time.sleep(sleep_time)
    
    # Se chegou aqui, não houve timeout
    return {
        'statusCode': 200,
        'body': {
            'message': 'Execução bem-sucedida',
            'sleep_time': sleep_time
        }
    }
