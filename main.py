import asyncio
import ssl
import uvicorn


async def main():
    # Secure server (HTTPS)
    config_https = uvicorn.Config(
        "api:app",
        host="127.0.0.1",
        port=8443,
        ssl_certfile="cert.pem",
        ssl_keyfile="key.pem",
        ssl_version=ssl.PROTOCOL_TLSv1_2,
        ssl_ciphers="AES128-GCM-SHA256"
    )
    server_https = uvicorn.Server(config_https)

    # Regular server (HTTP)
    config_http = uvicorn.Config(
        "api:app",
        host="127.0.0.1",
        port=8000
    )
    server_http = uvicorn.Server(config_http)

    await asyncio.gather(
        server_https.serve(),
        server_http.serve()
    )

if __name__ == "__main__":
    asyncio.run(main())