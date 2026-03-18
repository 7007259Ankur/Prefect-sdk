import asyncio
from prefect.deployments import run_deployment
import settings   # 👈 auto applies env

async def trigger():
    result = await run_deployment("my-flow/test-deployment")
    print(result)

asyncio.run(trigger())