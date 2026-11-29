from concurrent import futures
import time
import grpc
import service_pb2 as pb
import service_pb2_grpc as rpc

users = {1: "Анна", 2: "Иван", 3: "Олег", 4: "Мария", 5: "Артём"}


class UserService(rpc.UserServiceServicer):
    def GetUser(self, request, context):
        if request.id not in users:
            context.abort(grpc.StatusCode.NOT_FOUND, "Пользователь не найден")
        time.sleep(0.1)
        return pb.UserReply(id=request.id, name=users[request.id])

    def ListUsers(self, request, context):
        for user_id, name in users.items():
            if not context.is_active():
                return
            time.sleep(0.03)
            yield pb.UserReply(id=user_id, name=name)


def main():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    rpc.add_UserServiceServicer_to_server(UserService(), server)
    if not server.add_insecure_port("127.0.0.1:50051"):
        raise RuntimeError("Порт занят")
    server.start()
    print("Сервер запущен", flush=True)
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        server.stop(0).wait()


if __name__ == "__main__":
    main()
