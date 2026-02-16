from os import getenv
from rq import Queue
from redis import Redis

redis_conn = Redis(host=getenv("REDIS_HOST"), port=getenv("REDIS_PORT"))
q = Queue(connection=redis_conn, name="image")
