import json
import logging
from datetime import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    """
    Lambda simples que retorna uma mensagem de olá mundo.
    Usada para demonstrar invocação síncrona.
    """
    
    # Obter timestamp da execução
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    logger.info(f"Horário exec....: {timestamp}")
    
    # Extrair nome do evento (se fornecido)
    nome = event.get('nome', 'Mundo')
    
    logger.info(f"Nome recebido...: {nome}")
    
    # Retornar resposta
    return {
        'statusCode': 200,
        'body': {
            'message': f'Olá {nome}!',
            'timestamp': timestamp,
            'event_received': event
        }
    }
