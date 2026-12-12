# Clase 2 · Guion de audio: «Lo que dicen las estrellas» (radio)

Texto aprobado por kopa el 2026-12-12 (clase2-horoscopo-borrador.md). Dos voces en Eleven v3 (Add Speaker: una caja por intervención) + música de Eleven Music; Claude mezcla con ffmpeg (cortinilla de entrada, fondo suave bajo las voces, cortinilla de salida, ecualización suave de radio).

## Voces (español de España)
- LOCUTOR: hombre de 30-40 años, voz de radio, alegre y con energía.
- TÍA PEPA: mujer de 55-65 años, cálida, cercana y un poco misteriosa.

## Voces · Eleven v3 (una caja por línea)
LOCUTOR: [entusiasmado, como un locutor de radio] ¡Buenos días! Hoy está con nosotros la tía Pepa, con el horóscopo de la semana. ¡Hola, tía Pepa! ¿Qué tal?
TÍA PEPA: [cariñosa] ¡Hola, guapo! Muy bien, gracias.
LOCUTOR: [curioso] Tía Pepa, ¿qué va a pasar esta semana?
TÍA PEPA: [misteriosa] Muchas cosas… [pausa] Pero primero dime: ¿de qué signo eres?
LOCUTOR: Soy Tauro.
TÍA PEPA: [sonriendo] ¡Ah, Tauro! Pues vas a tener mucha suerte y, de salud, vas a estar muy bien.
LOCUTOR: [ilusionado] ¡Ojalá! [riendo] Y lo de la salud… [golpes en la madera] ¡toco madera!
TÍA PEPA: [tranquila] Y ahora, vamos a ver lo que dicen las estrellas para los demás signos.
TÍA PEPA: [voz cálida y segura, sin prisa] Aries. [pausa corta] Esta semana tu jefa va a estar muy contenta contigo: ¡sigue así! [pausa] Géminis. [pausa corta] Estos días vas a estar un poco celoso: [suspira] respira, que no es para tanto. [pausa] Cáncer. [pausa corta] Alguien de tu familia te va a llamar con una noticia muy buena. [pausa] Leo. [pausa corta] En el amor, todo va a ir muy bien: ¡vas a estar más guapo que nunca! [pausa] Virgo. [pausa corta] Si quieres cambiar de casa, esta semana vas a encontrar el piso perfecto. [pausa] Libra. [pausa corta] Si no tienes pareja, el amor va a llegar cuando menos lo esperas. [pausa] Escorpio. [pausa corta] Un vecino un poco pesado te va a poner nervioso, pero tú, tranquilo. [pausa] Sagitario. [pausa corta] Es el momento de decir que sí a algo nuevo: no tienes nada que perder. [pausa] Capricornio. [pausa corta] Trabajas mucho y por fin vas a ganar más dinero. [pausa] Acuario. [pausa corta] Cuidado con el dinero: esta semana vas a gastar mucho. [pausa] Piscis. [pausa corta] Esta semana vas a estar un poco en las nubes, así que no es buen momento para tomar decisiones importantes.
LOCUTOR: [riendo] ¡Madre mía, tía Pepa, qué semana! ¿Y tú? ¿Vas a tener suerte?
TÍA PEPA: [riendo] ¡Qué va! A mí las estrellas nunca me dicen nada… [alegre] ¡Hasta la semana que viene!
LOCUTOR: [alegre] ¡Gracias, tía Pepa! ¡Hasta luego!

## Música · Eleven Music (instrumental, sin voces)
1. Cortinilla (entrada y salida), 8 s: «Upbeat Spanish morning radio show jingle, bright acoustic guitar, light brass stabs and hand claps, cheerful and warm, ends with a clean final hit, instrumental, no vocals, 8 seconds.»
2. Fondo, 2 min 30 s: «Soft, light background music for a radio horoscope segment, gentle harp and warm synth pads over a soft brushed shuffle beat, a touch of mystery but friendly, steady and even volume with no big changes, instrumental, no vocals, 2 minutes 30 seconds.»

## Archivos que necesita Claude
- voces.mp3 (todo el diálogo en un archivo), cortinilla.mp3, fondo.mp3. Si el efecto [golpes en la madera] suena mal, se borra la etiqueta y se vuelve a generar.
