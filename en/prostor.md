---
layout: project
title: "Prostor"
permalink: /en/prostor/
description: "A graphics engine for AI agents: open worlds with beautiful graphics, Scala 3 and Vulkan 1.3"
image: /assets/images/prostor/islands.jpg
ref: prostor-home
---

<p class="lead">A graphics engine for AI agents: you tell the LLM what game you want, give it the engine, and it makes an open world with beautiful graphics right away.</p>

![A plane over islands at sunset](/assets/images/prostor/islands.jpg)

{% include agent-prompt.html %}

<p class="links">
  <a href="https://github.com/Kright/Prostor">GitHub</a>
  <a href="https://www.youtube.com/watch?v=Yk99zl-ugh0" hreflang="ru">Video with cars and a plane (in Russian)</a>
  <a href="https://github.com/Kright/Prostor/blob/master/docs/game-agents.md">Docs for your agent</a>
  <a href="#try">Try it</a>
  <a href="#notes">Notes about the engine</a>
</p>

It's written in Scala 3 and Vulkan 1.3, runs on Windows, Linux and Steam Deck, MIT license.

It's not a whole game engine. There's no physics or sound in it, you write the game loop yourself, and Prostor draws the world.

<div class="gallery">
  <figure>
    <img src="/assets/images/prostor/clouds.jpg" alt="A plane above the clouds">
    <figcaption>Volumetric clouds you can fly through</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/stars.jpg" alt="A plane under a starry sky">
    <figcaption>Real stars for the date, time and place</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/reflections.jpg" alt="An island reflected in a polished wing">
    <figcaption>Ray-traced reflections</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/night.jpg" alt="A street with streetlights at night">
    <figcaption>A street at night, the streetlights cast shadows</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/drift.jpg" alt="A car in tire smoke">
    <figcaption>Tire smoke</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/editor.jpg" alt="The scene editor">
    <figcaption>The scene editor, the controls are similar to Blender</figcaption>
  </figure>
</div>

## What it can do

- A physically based sky: the date, time and place on Earth give you the sun, the moon, the planets and 9600 real stars
- Volumetric clouds you can fly through
- Light in real units, lux and candela, and an "eye" that adapts to the lighting. Noon, sunset and a night with streetlights work in one program without tweaking the brightness
- Shadows from the sun, the moon and streetlights, even if there are a thousand streetlights on the street
- Ray-traced reflections, if the GPU supports them
- Smoke that gets lit by streetlights and the low sun
- Large worlds: coordinates are `Double`, pieces of the world are loaded on the fly
- Three monitors as three views of one frame, each with its own angle

An agent can check its own work: the game runs without a window and saves a frame to a png, and a running program answers questions over MCP.

## Try it {#try}

You need JDK 25, sbt and a GPU with Vulkan 1.3. The quickest thing to look at is the plane over the islands:

```bash
git clone https://github.com/Kright/Prostor
cd Prostor
sbt islands/run
```

The first run spends a few minutes compiling the engine. The mouse steers the plane, Shift and Ctrl are the throttle, and Tab switches between the sunset, the clouds, a village at dusk and the stars.

How to add the engine to your own project is described in the [README](https://github.com/Kright/Prostor#readme). If an agent is going to write the game, give it [docs/game-agents.md](https://github.com/Kright/Prostor/blob/master/docs/game-agents.md).

## What's not there yet

- This is the very first version, the API will still change
- No ready-made grass, trees, roads or lakes yet, I'll get to work on them next
- No ambient occlusion, rain, snow or glTF animations yet either
- VR is planned
- There may be problems on integrated Intel graphics
- Currently no macOS
- Phones and browsers will never be supported: the engine is low-level, on top of desktop Vulkan

If something's missing or broken, write in the [issues](https://github.com/Kright/Prostor/issues).

## Notes about the engine {#notes}

{% include notes.html lang="en" posts=site.tags.prostor %}
