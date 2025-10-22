
import asyncio
import aiohttp
import base64


async def main():
    session = aiohttp.ClientSession()

    auth_value = "roaroar@funk.ru:hoh535op23"
    encoded_auth_value = base64.b64encode(auth_value.encode("utf-8")).decode("utf-8")
    headers = {"Authorization": f"Basic {encoded_auth_value}"}
    baseURL = "http://localhost:8000"
    json = {
        "title": "Sell the my Funko collections",
        "description": "There's many options to find your lovely Funko Pop. Come and see it!"
    }
    response = await session.post(f"{baseURL}/advert", json=json, headers=headers)

    print(await response.text())
    await session.close()


asyncio.run(main())