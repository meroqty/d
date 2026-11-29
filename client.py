import grpc
import service_pb2 as pb
import service_pb2_grpc as rpc


def main():
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        stub = rpc.UserServiceStub(channel)
        try:
            user = stub.GetUser(pb.UserRequest(id=1), timeout=2)
            print("Unary:", user.id, user.name)
            print("Streaming:")
            for user in stub.ListUsers(pb.UserRequest(), timeout=2):
                print(user.id, user.name)
        except grpc.RpcError as error:
            print(error.code().name, error.details())
            raise SystemExit(1)


if __name__ == "__main__":
    main()
