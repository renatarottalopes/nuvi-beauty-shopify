import asyncio,json,base64,os
from playwright.async_api import async_playwright
R=json.load(open("roteiros.json")); OUT=os.path.expanduser("~/Desktop/Nuvi Beauty/Reels")
os.makedirs(OUT,exist_ok=True)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome",headless=False,args=["--window-size=1100,2000","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file://"+os.path.dirname(os.path.abspath(__file__))+"/render.html"); await pg.wait_for_function("!!window.IMGS && typeof window.rodar===\"function\"")
        jobs=[("p",k,v,v["arq"]) for k,v in R.items()]+[("kit",None,{},"07-leve-4-por-100")]
        for tipo,ch,d,arq in jobs:
            b64=await pg.evaluate("([a,b,c])=>rodar(a,b,c)",[tipo,ch,d])
            f=f"{OUT}/nuvi-reel-{arq}.mp4"; open(f,"wb").write(base64.b64decode(b64)); print(arq, os.path.getsize(f)//1024,"KB",flush=True)
        await b.close()
asyncio.run(m())
