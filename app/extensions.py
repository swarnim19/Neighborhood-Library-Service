from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import redis
from elasticsearch import Elasticsearch

db = SQLAlchemy()
migrate = Migrate()


class RedisClient:
    def __init__(self):
        self.client = None

    def init_app(self, app):
        self.client = redis.from_url(app.config['REDIS_URL'])


class ESClient:
    def __init__(self):
        self.client = None

    def init_app(self, app):
        self.client = Elasticsearch([app.config['ELASTICSEARCH_URL']])


redis_client = RedisClient()
es_client = ESClient()
