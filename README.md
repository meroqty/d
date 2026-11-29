# Практика №7. gRPC и асинхронность

Установка зависимостей:

```bash
python -m pip install grpcio grpcio-tools
```

Файлы `service_pb2.py` и `service_pb2_grpc.py` уже созданы по контракту. Для повторной генерации стандартным инструментом:

```bash
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
```

Запуск сервера:

```bash
python server.py
```

В другом терминале:

```bash
python client.py
python client_async.py
```

Сервер работает на 127.0.0.1:50051. GetUser возвращает одного пользователя, ListUsers передаёт список потоком. Асинхронный клиент сравнивает последовательное и параллельное получение пяти пользователей. Остановка сервера — Ctrl+C.

Сгенерированные файлы в архиве получены из дескриптора protoc с помощью Python. Стандартная команда выше позволяет заменить их эквивалентными файлами grpcio-tools.
