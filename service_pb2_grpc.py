import grpc
import service_pb2 as pb


class UserServiceStub:
    def __init__(self, channel):
        self.GetUser = channel.unary_unary(
            "/practice.UserService/GetUser",
            request_serializer=pb.UserRequest.SerializeToString,
            response_deserializer=pb.UserReply.FromString,
        )
        self.ListUsers = channel.unary_stream(
            "/practice.UserService/ListUsers",
            request_serializer=pb.UserRequest.SerializeToString,
            response_deserializer=pb.UserReply.FromString,
        )


class UserServiceServicer:
    def GetUser(self, request, context):
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "Not implemented")

    def ListUsers(self, request, context):
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "Not implemented")


def add_UserServiceServicer_to_server(servicer, server):
    handlers = {
        "GetUser": grpc.unary_unary_rpc_method_handler(
            servicer.GetUser,
            request_deserializer=pb.UserRequest.FromString,
            response_serializer=pb.UserReply.SerializeToString,
        ),
        "ListUsers": grpc.unary_stream_rpc_method_handler(
            servicer.ListUsers,
            request_deserializer=pb.UserRequest.FromString,
            response_serializer=pb.UserReply.SerializeToString,
        ),
    }
    server.add_generic_rpc_handlers((grpc.method_handlers_generic_handler("practice.UserService", handlers),))
