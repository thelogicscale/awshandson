import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    for record in event['Records']:
        message_id = record['messageId']
        body = record['body']

        logger.info(f"messageId={message_id} | body={body}")
        print(f"Processing message: {body}")

    return {
        'statusCode': 200,
        'body': json.dumps('Messages processed successfully')
    }

