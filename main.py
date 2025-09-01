import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command('Dato')
async def data(ctx):
    dato = random.randint(10)
    if dato == 0:
        await ctx.send(f"Los arboles pueden producir hasta 2kilos de Co2 al año")
    elif dato == 1:
        await ctx.send(f'Cada año la contaminacion del aire causa mas de 7 Millones de muertes prematuras al año')
    elif dato == 2:
        await ctx.send(f'El cambio climático es causado principalmente por el ser humano')
    elif dato == 1:
        await ctx.send(f'Cada minuto se vierte en los océanos el equivalente a un camión de basura lleno de plástico')
    elif dato == 2:
        await ctx.send(f'El 40% de los ríos y lagos del mundo están demasiado contaminados para nadar, pescar o beber agua.')
    elif dato == 1:
        await ctx.send(f'Más del 90% de las aves marinas han ingerido plástico al menos una vez en su vida, confundiéndolo con alimento.')
    elif dato == 2:
        await ctx.send(f'La contaminación del aire cuesta a la economía mundial más de 8 billones de dólares al año en gastos de salud y pérdida de productividad.')
    elif dato == 1:
        await ctx.send(f'Los microplásticos se han encontrado en el aire de zonas montañosas remotas, lo que demuestra que viajan largas distancias con el viento.')
    elif dato == 2:
        await ctx.send(f'El 80% de las aguas residuales del planeta se vierten sin tratamiento adecuado, contaminando ríos y mares.')
    elif dato == 1:
        await ctx.send(f'El deshielo del Ártico libera contaminantes atrapados durante décadas, como pesticidas y mercurio, que vuelven a circular en el ambiente.')
    elif dato == 2:
        await ctx.send(f'La contaminación atmosférica es responsable de una de cada nueve muertes en el mundo, lo que la convierte en un factor de riesgo mayor que la malnutrición.')
