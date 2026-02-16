# Бот для генерации картинок со встроенной моделью.


Данный бот умеет создавать картинки по запросу пользователя.
Картинки генерирует  модель stable-diffusion-v1-5.
Бот работает в polling режиме, используется очередь redis queue.


## Для запуска используется docker compose
* `docker compose build`
* `docker compose up`
![image](schema.png)