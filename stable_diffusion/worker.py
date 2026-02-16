from os import getenv
from rq import Queue, Worker
from rq.connections import RedisConnection
from redis import Redis

redis_conn = Redis(host=getenv("REDIS_HOST"), port=getenv("REDIS_PORT"))
with RedisConnection(redis_conn):
    worker = Worker(["image"])
    worker.work()


