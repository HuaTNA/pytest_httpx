from typing import Any

from pytest_httpx import HTTPXMock
from pytest_httpx._httpx_compat import HTTPXBackend


class RecordingCallback(list[Any]):
    def __init__(self, backend: HTTPXBackend) -> None:
        super().__init__()
        self.backend = backend

    def __call__(self, request: Any) -> Any:
        self.append(request)
        return self.backend.httpx.Response(201, text="recorded")


def test_false_valued_callback(httpx_mock: HTTPXMock, backend: HTTPXBackend) -> None:
    callback = RecordingCallback(backend)
    httpx_mock.add_callback(callback)

    with backend.httpx.Client() as client:
        response = client.get("https://test_url")

    assert response.status_code == 201
    assert response.text == "recorded"
    assert callback == [httpx_mock.get_request()]


async def test_false_valued_callback_async_client(
    httpx_mock: HTTPXMock, backend: HTTPXBackend
) -> None:
    callback = RecordingCallback(backend)
    httpx_mock.add_callback(callback)

    async with backend.httpx.AsyncClient() as client:
        response = await client.get("https://test_url")

    assert response.status_code == 201
    assert response.text == "recorded"
    assert callback == [httpx_mock.get_request()]
