import discord
from discord.ext import commands
import random
import os
from psw import gen_pass
import requests

intents = discord.Intents.default() #Permiso
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

descompocision = {
    "plastico": "El plástico puede tardar entre 100 y 1000 años en descomponerse.",
    "vidrio": "El vidrio puede tardar más de 4000 años en descomponerse.",
    "papel": "El papel tarda aproximadamente entre 2 y 5 meses.",
    "banana": "La cáscara de banana tarda entre 2 y 5 semanas.",
    "lata": "Una lata de aluminio tarda aproximadamente 200 años.",
    "pilas": "Las pilas pueden contaminar durante más de 500 años.",
    "carton": "El cartón tarda aproximadamente entre 2 y 6 meses en descomponerse.",
    "ropa": "La ropa puede tardar entre 1 y 40 años en descomponerse, dependiendo del material.",
    "cubiertos": "Puede tardar 600 años en descomponerse",
    "auto": "Puede tardar más de 100 años en descomponerse completamente.",
    "madera": "La madera tarda entre 1 y 3 años en descomponerse.",
    "botella": "Una botella de plástico puede tardar hasta 500 años en descomponerse.",
    "chicle": "El chicle tarda aproximadamente 5 años en descomponerse.",
    "colilla": "Una colilla de cigarro tarda entre 1 y 10 años en descomponerse.",
    "tetrapak": "Los envases Tetra Pak tardan alrededor de 30 años en descomponerse.",
    "neumatico": "Un neumático puede tardar más de 600 años en descomponerse.",
    "unicel": "El unicel o tecnopor puede tardar más de 500 años en descomponerse.",
    "algodon": "La ropa de algodón tarda entre 1 y 5 meses en descomponerse.",
}

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def hi(ctx):
    await ctx.send("Hola amigo soy Sofia")

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeat a menssage multiple times."""
    for i in range(times):
        await ctx.send(content)

# 🎲 SUERTE
@bot.command()
async def suerte(ctx):
    frases = [
        "Hoy tendrás mucha suerte 🍀",
        "Mejor quédate en casa 😅",
        "Algo inesperado te sorprenderá 👀",
        "Hoy no es tu día... pero mañana sí 😎"
    ]
    await ctx.send(random.choice(frases))

# 🤯 VERDAD O RETO
@bot.command()
async def vor(ctx):
    opciones = ["verdad", "reto"]
    await ctx.send(f"{ctx.author.mention} te toca: {random.choice(opciones)} 😏")

# 🧠 ADIVINA EL NÚMERO
@bot.command()
async def adivina(ctx, numero: int):
    secreto = random.randint(1, 10)
    if numero == secreto:
        await ctx.send("🎉 ¡Le acertaste!")
    else:
        await ctx.send(f"❌ Era {secreto}, casi...")

@bot.command()
async def psw(ctx):
    password = gen_pass(8)
    await ctx.send(f"Tu contraseña segura es: {password}")    

@bot.command()
async def meme(ctx):
    img_name = random.choice(os.listdir('imagenes'))
    with open(f'imagenes/{img_name}', 'rb') as f:
        picture = discord.File(f)
 
    await ctx.send(file=picture)

#memes categorias
memes = {
    "animales": [
        'imagenes/animales1.jpeg',
        'imagenes/animales2.jpg'
    ],
    "gaming": [
        'imagenes/gamings1.png',
        'imagenes/gamings2.jpeg'
    ],
    "escuela": [
        'imagenes/escuela1.png',
        'imagenes/escuela2.webp'
    ]
}

@bot.command()
async def mem(ctx, categoria):
    categoria = categoria.lower()

    if categoria in memes:
        archivo = random.choice(memes[categoria])
        with open(archivo, 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('dog')
async def dog(ctx):
    '''Una vez que llamamos al comando dog, 
    el programa llama a la función get_dog_image_url'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)

@bot.command()
async def descom(ctx, *, objeto):
    objeto = objeto.lower()
    if objeto in descompocision.keys():
        await ctx.send(f"Resultado:    {descompocision[objeto]}")
    else:
        await ctx.send("❌ No encontre informacion de este objeto")

bot.run("")
