from google.protobuf import descriptor_pool
from google.protobuf.internal import builder

DESCRIPTOR = descriptor_pool.Default().AddSerializedFile(b'\n\rservice.proto\x12\x08practice"\x1d\n\x0bUserRequest\x12\x0e\n\x02id\x18\x01 \x01(\x05R\x02id"/\n\tUserReply\x12\x0e\n\x02id\x18\x01 \x01(\x05R\x02id\x12\x12\n\x04name\x18\x02 \x01(\tR\x04name2\x7f\n\x0bUserService\x125\n\x07GetUser\x12\x15.practice.UserRequest\x1a\x13.practice.UserReply\x129\n\tListUsers\x12\x15.practice.UserRequest\x1a\x13.practice.UserReply0\x01b\x06proto3')
builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, globals())
builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, "service_pb2", globals())
