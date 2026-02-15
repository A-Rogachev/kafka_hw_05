.DEFAULT_GOAL := start

.PHONY: help start check stop topic1 topic2

help:   ## - Выводит список команд
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

start:  ## - Запускает все контейнеры
	sudo docker compose up -d

check:  ## - Псевдоним для команды просмотра запущенных контейнеров в docker compose
	sudo docker compose ps -a

stop:  ## - Удаляет все контейнеры
	sudo docker compose down -v --remove-orphans

topic1:  ## Логи консьюмера для чтения сообщений из топика topic-1
	sudo docker compose logs -f topic1

topic2:  ## Логи консьюмера для чтения сообщений из топика topic-2
	sudo docker compose logs -f topic2