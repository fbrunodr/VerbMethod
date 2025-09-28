# What is this?

Inspired on the youtube video titled [Learn 2000 Words in 7 Days and Understand 90% of Any Language: The Ultimate Strategy](https://youtu.be/etywD4c7S6U?si=bmc-zfER0dANGaqF), I made a simple script to automatize the process of generating the sample phrases and audio of the language you are learning, so you can get quality content on day 1 and focus on learning the language, instead of expending time looking for sources and evaluating them (which is particularly hard considering you don't know the language in the first place).

## How to use this repo

First you must provide the verbs of your target language in a txt file called `verbs.txt`. There should be one verb per line, like:

```txt
sein
haben
werden
können
müssen
```

Then you have to install the project dependencies:

```sh
uv sync
```

If you don't have uv installed just google how to install uv for python. Then, Create a `.env` file and provide your OpenAI api key (see `.env.example`). Finally you can run the project:

```sh
uv run python main.py german
```

The last argument is your target language.

After the run is complete it will generate the following artifacts:

1. `phrases.txt` with the generated phrases in the target language, in the same order of the verbs provided in `verbs.txt`.
2. `speech/` a directory with all the phrases read by AI (sounds like an ebook reader).
3. `speech.mp3`, an audio file with all of `speech/` files merged, so you can play them all at once in loop.



## Costs

I ran this and generated short stories and audio for the most common 1054 german verbs. It took ~3 hours (I am sorry, I didn't measure time properly for this experiment and I am not doing again) and costest a bit less than 4 USD in OpenAI api costs (of course this may very a lot if you change prompt and language, I am just providing a baseline of comparison). If you want the data for german in particular you can just ask me instead of waiting and expending your money.

I tested in brazilian portuguese (my native language) for some verbs and the generated texts and speeches are fairly good (mind you it sounds like ebook voice and reads slowly, you can play with the `VOICE_PROMPT` to change this).
