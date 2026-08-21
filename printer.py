import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

print("Badge printer is waiting for print requests...")

while True:
    item = redis_client.blpop("print_queue")

    print(item)