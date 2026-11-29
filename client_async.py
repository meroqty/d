import asyncio
import time
import grpc
import service_pb2 as pb
import service_pb2_grpc as rpc


async def get_user(stub, user_id):
    return await stub.GetUser(pb.UserRequest(id=user_id), timeout=2)


async def main():
    async with grpc.aio.insecure_channel("127.0.0.1:50051") as channel:
        stub = rpc.UserServiceStub(channel)
        try:
            await asyncio.wait_for(channel.channel_ready(), timeout=2)
            start = time.perf_counter()
            sequential = [await get_user(stub, i) for i in range(1, 6)]
            t1 = time.perf_counter() - start

            start = time.perf_counter()
            parallel = await asyncio.gather(*(get_user(stub, i) for i in range(1, 6)))
            t2 = time.perf_counter() - start

            assert sequential == parallel
            print("Пользователи:", ", ".join(user.name for user in parallel))
            print(f"Последовательно: {t1:.4f} с")
            print(f"Параллельно: {t2:.4f} с")
            print(f"Ускорение: {t1 / t2:.2f} раза")
        except grpc.aio.AioRpcError as error:
            print(error.code().name, error.details())
            raise SystemExit(1)
        except asyncio.TimeoutError:
            print("Сервер недоступен")
            raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(main())
